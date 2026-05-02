import numpy as np
from deepface import DeepFace

class FaceRecognizer:

    def __init__(self):
        self.known_faces = []
        self.known_names = []

    def load_dataset(self, dataset_paths, names):
        self.known_names = names

        for img_path in dataset_paths:
            print("Loading:", img_path)

            embedding = DeepFace.represent(
                img_path=img_path,
                model_name="Facenet",
                detector_backend="retinaface",
                enforce_detection=True
            )[0]["embedding"]

            self.known_faces.append(embedding)

        print("Dataset loaded successfully!\n")

    def recognize_faces(self, image_path):
        print("Processing image:", image_path)

        representations = DeepFace.represent(
            img_path=image_path,
            model_name="Facenet",
            detector_backend="retinaface",
            enforce_detection=True
        )

        print("Faces detected:", len(representations))

        results = []

        for i, rep in enumerate(representations):

            embedding = rep["embedding"]

            distances = []

            for known_face in self.known_faces:
                dist = np.linalg.norm(
                    np.array(embedding) - np.array(known_face)
                )
                distances.append(dist)

            min_dist = min(distances)
            index = distances.index(min_dist)

            if min_dist < 12:
                name = self.known_names[index]
            else:
                name = "Unknown"

            results.append(name)

        return results