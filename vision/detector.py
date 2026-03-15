import cv2
import mediapipe as mp

class GestureDetector:

    def __init__(self):

        self.mpHands=mp.solutions.hands
        self.hands=self.mpHands.Hands(max_num_hands=1)
        self.draw=mp.solutions.drawing_utils

        self.tips=[4,8,12,16,20]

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