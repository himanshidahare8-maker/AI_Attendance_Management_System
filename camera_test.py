import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera open nahi hua!")
else:
    print("Camera successfully connected!")

    while True:
        success, frame = camera.read()

        if not success:
            print("Frame capture nahi hua!")
            break

        cv2.imshow("AI Attendance - Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

camera.release()
cv2.destroyAllWindows()