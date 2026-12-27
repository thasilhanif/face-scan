import cv2
import os
SAVE_DIR="FACES"
os.makedirs(SAVE_DIR, exist_ok=True)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
if face_cascade.empty():
    raise SystemExit("Error: Could not load face detector.")

camera = cv2.VideoCapture(0)
try:
    if not camera.isOpened():
        print("Error: Could not open camera.")
        raise SystemExit(1)
    print("instructions: Press 's' to save a face, 'q' to quit.")
    img_count = 0
    while True:
        success, frame = camera.read()
        if not success or frame is None or frame.size == 0:
            print("Error: Could not read frame.")
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=5, minSize=(30, 30))
        croped_faces = []
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            croped_face = frame[y:y + h, x:x + w]
            croped_faces.append(croped_face)
        cv2.imshow("Detected Faces", croped_faces[-1] if croped_faces else frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            if len(croped_faces) > 0:
                file_path = os.path.join(SAVE_DIR, f"face_{img_count}.jpg")
                if cv2.imwrite(file_path, croped_faces[-1]):
                    print(f"Saved face image to {file_path}")
                    img_count += 1
                else:
                    print(f"Error: Could not save face image to {file_path}")
            
            else:
                print("no face detected or 's' not pressed. Press 'q' to quit.")
        elif key == ord('q'):
            print("Quitting...")
            break
finally:
    camera.release()
    cv2.destroyAllWindows()