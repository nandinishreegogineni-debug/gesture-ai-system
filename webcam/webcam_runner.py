import cv2
import requests
import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from vision.detector import GestureDetector

detector=GestureDetector()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
def get_gesture(f):

    if f == [0,0,0,0,0]:
        return "FIST"

    if f == [0,1,0,0,0]:
        return "ONE"

    if f == [0,1,1,0,0]:
        return "TWO"

    if f == [0,1,1,1,0]:
        return "THREE"

    if f == [0,1,1,1,1]:
        return "FOUR"

    if f == [1,1,1,1,1]:
        return "FIVE"

    if f == [1,0,0,0,0]:
        return "THUMBS_UP"

    if f == [0,0,0,0,1]:
        return "PINKY"

    if f == [1,1,0,0,1]:
        return "ROCK"

    if f == [1,1,0,0,0]:
        return "OK"

    return "UNKNOWN"

while True:

    success, frame = cap.read()

    if not success:
       print("Webcam not detected")
       break

    lmList,frame=detector.detect(frame)

    if len(lmList)!=0:

        fingers=detector.finger_state(lmList)
        print(fingers)
        gesture = get_gesture(fingers)
        

        try:

            requests.post(
            "http://127.0.0.1:8000/gesture",
             json={"gesture": gesture}
             )

        except:
            pass
        time.sleep(5.0)
    cv2.imshow("Gesture AI",frame)

    if cv2.waitKey(1)==27:
        break
cap.release()
cv2.destroyAllWindows()