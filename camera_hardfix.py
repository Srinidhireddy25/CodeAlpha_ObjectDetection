import cv2

# FORCE DirectShow backend (important fix for Windows)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Wait a moment for camera to initialize
import time
time.sleep(1)

if not cap.isOpened():
    print("Camera cannot be opened")
    exit()

while True:
    ret, frame = cap.read()

    if not ret or frame is None:
        print("Frame not received - trying again")

        # Try re-opening camera
        cap.release()
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        continue

    cv2.imshow("Camera Hard Fix", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()