from ultralytics import YOLO
import cv2

# Load model
model = YOLO("yolov8n.pt")

# Open camera (your working fix)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not opened")
    exit()

while True:
    ret, frame = cap.read()

    if not ret or frame is None:
        print("Frame not received")
        continue

    # YOLO tracking (THIS IS CORRECT WAY)
    results = model.track(frame, persist=True, verbose=False)

    # Draw results
    annotated_frame = results[0].plot()

    # Show output
    cv2.imshow("YOLO Object Detection + Tracking", annotated_frame)

    # Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()