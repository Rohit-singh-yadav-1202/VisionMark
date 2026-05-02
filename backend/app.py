from flask import Flask, request, jsonify, render_template_string
from face_recognition import FaceRecognizer
import os

app = Flask(__name__)

recognizer = FaceRecognizer()

# Dataset
dataset_paths = [
    "dataset/abhishek.jpeg",
    "dataset/aniket.jpeg",
    "dataset/marvin princey.jpeg",
    "dataset/rohit singh yadav.jpeg",
    "dataset/Sachin.jpeg",
    "dataset/yash bisht.jpeg",
    "dataset/zahid laman.jpeg",
    "dataset/sumit.jpeg",
    "dataset/subham.jpeg",
    "dataset/raghav.jpeg"
]

names = [
    "abhishek","aniket","marvin princey",
    "rohit singh yadav","sachin","yash bisht","zahid laman",
    "sumit","subham","raghav"
]

recognizer.load_dataset(dataset_paths, names)

# Ensure test folder exists
os.makedirs("test", exist_ok=True)

# ================= FRONTEND =================
UPLOAD_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Attendance System</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(to right, #667eea, #764ba2);
            color: white;
            text-align: center;
            padding: 40px;
        }

        .container {
            background: white;
            color: black;
            padding: 30px;
            border-radius: 12px;
            width: 400px;
            margin: auto;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }

        h2 {
            margin-bottom: 20px;
        }

        input[type="file"] {
            margin: 15px 0;
        }

        button {
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background: #5a67d8;
        }

        ul {
            list-style: none;
            padding: 0;
        }

        li {
            background: #e6fffa;
            color: #065f46;
            margin: 8px 0;
            padding: 10px;
            border-radius: 6px;
            font-weight: bold;
        }

        .empty {
            color: red;
            font-weight: bold;
        }
    </style>
</head>

<body>

<div class="container">

    <h2> AI Attendance System</h2>

    <input type="file" id="imageInput" required>
    <br>

    <button onclick="uploadImage()">Check Attendance</button>

    <h3> Present Students</h3>
    <ul id="studentList"></ul>

</div>

<script>
async function uploadImage() {

    const fileInput = document.getElementById("imageInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select an image");
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    const response = await fetch("/attendance", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    const list = document.getElementById("studentList");
    list.innerHTML = "";

    if (data.present && data.present.length > 0) {
        data.present.forEach(name => {
            if (name !== "Unknown") {
                const li = document.createElement("li");
                li.textContent = name;
                list.appendChild(li);
            }
        });
    } else {
        list.innerHTML = "<li class='empty'>No students detected</li>";
    }
}
</script>

</body>
</html>
"""

# ================= ROUTES =================

@app.route("/")
def home():
    return render_template_string(UPLOAD_PAGE)


@app.route("/attendance", methods=["POST"])
def attendance():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    file_path = "test/input.jpg"
    file.save(file_path)

    results = recognizer.recognize_faces(file_path)

    # Remove duplicates + remove Unknown
    present = list(set([name for name in results if name != "Unknown"]))

    return jsonify({
        "present": present
    })


# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True)