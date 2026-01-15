import cv2
import os
dataset_path = "data_set/lightning"
cascade_path = "scripts/haarcascade_frontalface_default.xml"
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

face_cascade = cv2.CascadeClassifier(cascade_path)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("camera nt aaccessible")
    exit()
count = 0
max_img = 40
while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
     
    )
    for(x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2 )
        face_crop = gray[y:y+h, x:x+w]

        count +=1
        file_name = f"{dataset_path}/User.{count}.jpg"
        cv2.imwrite(file_name, face_crop )
        cv2.putText(
            frame,
            f"images captured:{count}",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255,0,0),
            2
        )
    cv2.imshow("face capture", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    if count >= max_img:
        break
cap.release()
cv2.destroyAllWindows()

