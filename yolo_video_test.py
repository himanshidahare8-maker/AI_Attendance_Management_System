
import cv2
from ultralytics import YOLO

model = YOLO("yolo11n.pt")

video_path = "videos/redpandacompress_CCTV recording.mp4"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: CCTV video open nahi hui!")
    exit()

# Store unique tracking IDs
unique_persons = set()

window_name = "CCTV - Person Detection"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 960, 540)

print("CCTV Video Started Successfully!")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Detect and track all persons
    results = model.track(
        frame,
        persist=True,
        classes=[0],
        conf=0.35,
        tracker="bytetrack.yaml",
        verbose=False
    )

    boxes = results[0].boxes

    # Currently visible persons
    current_count = len(boxes)

    # Collect unique tracking IDs
    if boxes.id is not None:
        ids = boxes.id.int().cpu().tolist()
        unique_persons.update(ids)

    # Draw boxes and tracking IDs
    output_frame = results[0].plot()

    cv2.putText(
        output_frame,
        f"Currently Visible: {current_count}",
        (30, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        output_frame,
        f"Total Unique Persons: {len(unique_persons)}",
        (30, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    display_frame = cv2.resize(output_frame, (960, 540))
    cv2.imshow(window_name, display_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print("Video Completed!")
print("Total Unique Persons Detected:", len(unique_persons))
