import cv2
import numpy as np
cap = cv2.VideoCapture(0)

count = 0
object_inside = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    # Define ROI (rectangle area)
    x1, y1, x2, y2 = 200, 150, 400, 350
    roi = frame[y1:y2, x1:x2]

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Detect RED color (you can change)
    lower_red = np.array([0, 120, 70])
    upper_red = np.array([10, 255, 255])

    mask = cv2.inRange(hsv, lower_red, upper_red)

    # Focus only inside ROI
    roi_mask = mask[y1:y2, x1:x2]

    # Count white pixels in ROI
    area = cv2.countNonZero(roi_mask)

    if area > 5000:  # object detected
        if not object_inside:
            object_inside = True
    else:
        if object_inside:
            count += 1
            object_inside = False

    # Draw rectangle (ROI)
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    # Show count
    cv2.putText(frame, f"Count: {count}", (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()