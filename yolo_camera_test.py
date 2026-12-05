
import cv2
from ultralytics import YOLO

# YOLO model load
model = YOLO("yolo11n.pt")

# Laptop camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera open nahi hua!")
    exit()

print("YOLO Camera Detection Started!")

while True:
    success, frame = camera.read()

    if not success:
        print("Frame capture failed!")
        break

    # Detect persons (COCO class 0 = person)
    results = model(frame, classes=[0], conf=0.5, verbose=False)

    # Person counting
    person_count = len(results[0].boxes)

    # Detection boxes
    output_frame = results[0].plot()

    cv2.putText(
        output_frame,
        f"Person Count: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Attendance - YOLO Person Detection", output_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
