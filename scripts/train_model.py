import cv2
import os
import numpy as np

dataset_path = "data_set/lightning"
trainer_path = "trainer/model.yml"

recognizer = cv2.face.LBPHFaceRecognizer_create()
face = []
labels = []
label_id = 0
for file_name in os.listdir(dataset_path):
    img_path = os.path.join(dataset_path, file_name)
    gray_img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    face.append(gray_img)
    labels.append(label_id)

labels = np.array(labels)
recognizer.train(face, labels )
recognizer.save(trainer_path)

print("Model trained successfully and saved!")
