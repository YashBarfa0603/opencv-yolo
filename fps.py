import cv2
import time

# Load video
cap = cv2.VideoCapture("traffic.mp4")

# Window
cv2.namedWindow("YOLO", cv2.WINDOW_NORMAL)
cv2.resizeWindow("YOLO", 1280, 720)

# Check
if not cap.isOpened():
    print("Video not found!")
    exit()

prev_time = time.time()

while True:

    ret, frame = cap.read()

    # Restart video
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # FPS
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time)
    prev_time = curr_time

    # FPS text
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Resize
    frame = cv2.resize(frame, (1280, 720))

    # Show frame
    cv2.imshow("YOLO", frame)

    # Slow speed + quit
    key = cv2.waitKey(50) & 0xFF

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()