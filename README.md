# VisionMark  
AI-Based Face Recognition Attendance System

# Overview  
VisionMark is an AI-powered attendance system that uses facial recognition to automate identity verification and eliminate manual attendance processes. It leverages pre-trained deep learning models to ensure accurate and efficient recognition.

# Features  
- Face recognition-based attendance system  
- Real-time identity verification  
- Image upload and processing  
- Multi-user facial dataset support  
- Automated attendance marking  

# Tech Stack  
- Backend: Python, Flask  
- AI/ML: DeepFace (FaceNet, RetinaFace)  
- Libraries: NumPy, OpenCV  
- Frontend: HTML, CSS  

# How It Works  
1. User uploads an image  
2. System detects faces using RetinaFace  
3. Face embeddings are generated using FaceNet  
4. Embeddings are compared with stored dataset  
5. Attendance is marked if a match is found  

# Installation & Setup  
```bash
git clone https://github.com/your-username/VisionMark.git
cd VisionMark
pip install -r requirements.txt
python app.py
