import cv2
from datetime import datetime

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Start webcam
cap = cv2.VideoCapture(0)

marked = False  # prevent multiple entries


def markAttendance():
    global marked
    if not marked:
        with open('attendance.csv', 'a') as f:
            now = datetime.now()
            dtString = now.strftime('%H:%M:%S')
            f.write(f'\nPresent,{dtString}')
        marked = True
        print("Attendance Marked")


while True:
    success, img = cap.read()

    if not success:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # Show number of faces
    cv2.putText(img, f'Faces: {len(faces)}', (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    for (x, y, w, h) in faces:
        # Draw rectangle
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Show label
        cv2.putText(img, "Face Detected", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # Instructions on screen
    cv2.putText(img, "Press S to mark | Q to quit", (20, 450),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    cv2.imshow('Webcam', img)

    # Keyboard controls
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
    elif key == ord('s'):
        markAttendance()

# Release resources
cap.release()
cv2.destroyAllWindows()