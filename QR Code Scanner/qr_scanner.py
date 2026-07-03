import cv2

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera open kaaledhu 😭")
    exit()

detector = cv2.QRCodeDetector()

while True:
    success, img = cap.read()

    if not success:
        continue

    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        print("QR Found:", data)

    cv2.imshow("QR Scanner AI", img)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()