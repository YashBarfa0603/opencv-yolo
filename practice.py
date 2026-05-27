import cv2
cap = cv2.VideoCapture(0)
# Simulated lane counts (baad mein YOLO se aayenge!)
lane_counts = {'North': 12, 'South': 5, 'East': 20, 'West': 8}
frame_number = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_number += 1
    # === Drawing zone ===
    # Title bar — top pe blue rectangle
    cv2.rectangle(frame, (0, 0), (640, 40), (180, 95, 24), -1)  # -1 = filled
    cv2.putText(frame, 'SMART TRAFFIC MONITOR', (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    # Lane counts dikhao
    for i, (lane, count) in enumerate(lane_counts.items()):
        y = 80 + i * 35
        color = (0, 255, 0) if count > 10 else (0, 200, 255)
        cv2.putText(frame, f'{lane}: {count} vehicles',
                    (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    # Frame counter — bottom right
    cv2.putText(frame, f'Frame: {frame_number}', (480, 460),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150, 150, 150), 1)
    # Busiest lane highlight karo
    busiest = max(lane_counts, key=lane_counts.get)
    cv2.putText(frame, f'Busiest: {busiest}!', (10, 240),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.imshow('Traffic Monitor', frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        cv2.imwrite('monitor_screenshot.jpg', frame)
        print('Screenshot saved!')
cap.release()
cv2.destroyAllWindows()