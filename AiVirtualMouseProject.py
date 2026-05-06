import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy
import keyboard

# Configurations
wCam, hCam = 1280, 720
frameR = 100  # Larger virtual mouse pad
smoothening = 5

# State variables
plocX, plocY = 0, 0
clocX, clocY = 0, 0


# Setup
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
detector = htm.handDetector(maxHands=1)
wScr, hScr = autopy.screen.size()

pTime = 0

while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]  # Index finger tip
        x2, y2 = lmList[12][1:] # Middle finger tip

        fingers= detector.fingersUp()
        cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

        # Gesture: Only index up → Move mouse
        if fingers== [0,1,0,0,0]:
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            autopy.mouse.move(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (0, 255, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # Gesture: Index + Middle → Left Click
        elif fingers== [0,1,1,0,0]:
            length, img, _ = detector.findDistance(8, 12, img)
            if length < 40:
                cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)
                autopy.mouse.click()

        # Gesture: Thumb up only → Right click
        elif fingers== [1,0,0,0,0]:
            autopy.mouse.click(autopy.mouse.Button.RIGHT)
            time.sleep(0.5)

        # Gesture: All fingers up → Scroll down
        elif fingers== [1,1,1,1,1]:
            autopy.mouse.scroll(0, -20)
            time.sleep(0.3)

        # Gesture: Fist → Scroll up
        elif fingers== [0,0,0,0,0]:
            autopy.mouse.smooth_scroll(0, 20)

            time.sleep(0.3)

        # Gesture: Thumb + Index pinch → Play/Pause media
        elif fingers== [1,1,0,0,0]:
            length, img, _ = detector.findDistance(4, 8, img)
            if length < 40:
                keyboard.press('play/pause media')  # Some OSes need key remapper to handle this
                keyboard.release('play/pause media')
                cv2.circle(img, (x1, y1), 15, (255, 255, 0), cv2.FILLED)
                time.sleep(0.5)

        # Gesture: Pinky only → Mute/unmute
        elif fingers== [0,0,0,0,1]:
            keyboard.press('volume_mute')
            keyboard.release('volume_mute')
            time.sleep(0.5)

    # FPS Display
    cTime = time.time()
    fps = 1 / (cTime - pTime) if pTime != 0 else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

    # Display window
    cv2.imshow("Virtual Mouse", img)
    cv2.waitKey(1)
