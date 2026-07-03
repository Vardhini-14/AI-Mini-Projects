import cv2
from cvzone.HandTrackingModule import HandDetector

camera = cv2.VideoCapture(1)

detector = HandDetector(detectionCon=0.8, maxHands=2)

while True:
    success, frame = camera.read()

    hands, frame = detector.findHands(frame)

    cv2.imshow("Hand Detector AI", frame)

    if cv2.waitKey(1) == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()