from ultralytics import YOLO
import cv2
import os

# YOLO model load
model = YOLO('yolov8n.pt')

# Image path
image_path = r'traffic.jpg'

# Check if image exists
if not os.path.exists(image_path):
    print("Image file not found!")
    exit()

# Read image
img = cv2.imread(image_path)

# Check if image loaded properly
if img is None:
    print("Failed to load image!")
    exit()

# YOLO detection
results = model(img)
result = results[0]

# Draw detections
for box in result.boxes:

    # Class ID and name
    class_id = int(box.cls[0])
    class_name = model.names[class_id]

    # Confidence
    confidence = float(box.conf[0])

    # Skip low confidence detections
    if confidence < 0.5:
        continue

    # Bounding box coordinates
    x1, y1, x2, y2 = map(int, box.xyxy[0])

    # ===== BOLD DETECTION BOX =====
    cv2.rectangle(
        img,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        4   # Thickness increased
    )

    # Label text
    label = f'{class_name.upper()} {confidence:.2f}'

    # Bigger readable font
    font_scale = 0.9
    font_thickness = 3

    # Get text size
    (lw, lh), _ = cv2.getTextSize(
        label,
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        font_thickness
    )

    # Prevent label from going outside image
    y_label = max(y1 - 15, lh + 15)

    # ===== FILLED BACKGROUND =====
    cv2.rectangle(
        img,
        (x1, y_label - lh - 12),
        (x1 + lw + 10, y_label + 5),
        (0, 255, 0),
        -1
    )

    # ===== BOLD BLACK TEXT =====
    cv2.putText(
        img,
        label,
        (x1 + 5, y_label - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        (0, 0, 0),
        font_thickness
    )

# Resize image to fit screen
screen_width = 1280
screen_height = 720

img = cv2.resize(img, (screen_width, screen_height))

# Create resizable window
cv2.namedWindow("YOLO Detection", cv2.WINDOW_NORMAL)

# Set window size
cv2.resizeWindow("YOLO Detection", screen_width, screen_height)

# Show image
cv2.imshow("YOLO Detection", img)

# Wait until key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()