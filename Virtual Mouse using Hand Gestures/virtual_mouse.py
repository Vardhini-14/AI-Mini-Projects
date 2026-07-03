import cv2
import pyautogui
import mediapipe as mp
import math

cap = cv2.VideoCapture(1)

mp_hands = mp.tasks.vision
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=VisionRunningMode.IMAGE,
    num_hands=1
)

detector = HandLandmarker.create_from_options(options)

screen_w, screen_h = pyautogui.size()

while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    result = detector.detect(mp_image)

    if result.hand_landmarks:
        hand = result.hand_landmarks[0]

        index = hand[8]
        thumb = hand[4]

        h, w, _ = frame.shape

        ix = int(index.x * w)
        iy = int(index.y * h)

        tx = int(thumb.x * w)
        ty = int(thumb.y * h)

        pyautogui.moveTo(
            screen_w * index.x,
            screen_h * index.y
        )

        dist = math.hypot(ix - tx, iy - ty)

        if dist < 30:
            pyautogui.click()
            pyautogui.sleep(1)

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()