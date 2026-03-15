import cv2
import mediapipe as mp
import pyautogui
pyautogui.FAILSAFE = False
import webbrowser
import subprocess
import os
import time
import threading

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

gesture_state = {
    "gesture": "NONE",
    "action": "NONE"
}

last_gesture=None
last_time=0
gesture_delay=2


@app.get("/status")
def get_status():
    return gesture_state


# -------------------------
# Gesture Detector
# -------------------------

class GestureDetector:

    def __init__(self):

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(max_num_hands=1)
        self.draw = mp.solutions.drawing_utils
        self.tips = [4,8,12,16,20]

    def detect(self,frame):

        rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        result=self.hands.process(rgb)

        lmList=[]

        if result.multi_hand_landmarks:

            for hand in result.multi_hand_landmarks:

                for id,lm in enumerate(hand.landmark):

                    h,w,c=frame.shape
                    cx,cy=int(lm.x*w),int(lm.y*h)

                    lmList.append((id,cx,cy))

                self.draw.draw_landmarks(
                    frame,
                    hand,
                    self.mpHands.HAND_CONNECTIONS
                )

        return lmList,frame


    def finger_state(self,lmList):

        fingers=[]

        if len(lmList)==0:
            return []

        if lmList[self.tips[0]][1] > lmList[self.tips[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        for i in range(1,5):

            if lmList[self.tips[i]][2] < lmList[self.tips[i]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers


# -------------------------
# Gesture Actions
# -------------------------

def perform_action(fingers):

    global last_gesture,last_time

    gesture=str(fingers)
    action="NONE"

    current_time=time.time()

    if gesture==last_gesture and current_time-last_time<gesture_delay:
        return

    last_gesture=gesture
    last_time=current_time

    print("Detected:",fingers)

    # ✊ FIST -> LOCK PC
    if fingers == [0,0,0,0,0]:
        pyautogui.press("space")
        action="PLAY_PAUSE_MEDIA"

    # ☝ ONE -> OPEN BROWSER
    elif fingers == [0,1,0,0,0]:
        webbrowser.open("https://google.com")
        action="OPEN_BROWSER"

    # ✌ TWO -> PLAY SOUND
    elif fingers == [0,1,1,0,0]:
        os.system("start C:\\Windows\\Media\\notify.wav")
        action="PLAY_SOUND"

    # 🤟 THREE -> VOLUME UP
    elif fingers == [0,1,1,1,0]:
        pyautogui.press("volumeup")
        action="VOLUME_UP"

    # ✋ FOUR -> VOLUME DOWN
    elif fingers == [0,1,1,1,1]:
        pyautogui.press("volumedown")
        action="VOLUME_DOWN"

    # 🖐 FIVE -> OPEN NOTEPAD
    elif fingers == [1,1,1,1,1]:
        subprocess.Popen("notepad.exe")
        action="OPEN_NOTEPAD"

    # 👍 THUMB -> CONFIRM
    elif fingers == [1,0,0,0,0]:
       pyautogui.press("enter")
       action="PRESS_ENTER"

    # 🤙 PINKY -> CLOSE WINDOW
    elif fingers == [0,0,0,0,1]:
       pyautogui.hotkey("win","down")
       action="MINIMIZE_WINDOW"

    # 🤘 ROCK -> OPEN YOUTUBE
    elif fingers == [1,1,0,0,1]:
        webbrowser.open("https://youtube.com")
        action="OPEN_YOUTUBE"

    # 👌 OK -> SCREENSHOT
    elif fingers == [1,1,0,0,0]:
        screenshot=pyautogui.screenshot()
        screenshot.save("gesture_screenshot.png")
        action="SCREENSHOT"

    gesture_state["gesture"]=gesture
    gesture_state["action"]=action


# -------------------------
# Webcam Loop
# -------------------------

def start_webcam():

    cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)

    detector=GestureDetector()

    while True:

        success,frame=cap.read()

        if not success:
            print("Camera error")
            break

        lmList,frame=detector.detect(frame)
        fingers=detector.finger_state(lmList)

        if fingers!=[]:
            perform_action(fingers)

        cv2.imshow("Gesture AI",frame)

        if cv2.waitKey(1)&0xFF==27:
            break

    cap.release()
    cv2.destroyAllWindows()


# -------------------------
# Start Webcam Thread
# -------------------------

@app.on_event("startup")
def start_system():

    thread=threading.Thread(target=start_webcam)
    thread.daemon=True
    thread.start()