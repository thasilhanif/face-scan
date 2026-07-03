import cv2
import os
SAVE_DIR="FACES"
os.makedirs(SAVE_DIR, exist_ok=True)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()
print("instructions: Press 's' to save a face, 'q' to quit.")
img_count = 0
while True:
    sucess, frame = camera.read()
    if not sucess:
        print("Error: Could not read frame.")
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=5, minSize=(30, 30))
    croped_faces = []
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        croped_face = frame[y:y + h, x:x + w]
        croped_faces.append(croped_face)
    cv2.imshow("Detected Faces", croped_face)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        if len(croped_faces) > 0:
            file_path = os.path.join(SAVE_DIR, f"face_{img_count}.jpg")
            cv2.imwrite(file_path, croped_faces[-1])
            print(f"Saved face image to {file_path}")
            img_count += 1
            
        else:
            print("no face detected or 's' not pressed. Press 'q' to quit.")
    elif key == ord('q'):
        print("Quitting...")
        break
camera.release()
cv2.destroyAllWindows()