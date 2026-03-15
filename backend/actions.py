import pyautogui
import webbrowser
import os

def perform_action(g):

    actions={

    "FIST":"STOP",
    "ONE":"OPEN_BROWSER",
    "TWO":"PLAY_SOUND",
    "THREE":"VOLUME_UP",
    "FOUR":"VOLUME_DOWN",
    "FIVE":"OPEN_NOTEPAD",
    "THUMBS_UP":"CONFIRM",
    "PINKY":"CLOSE_WINDOW",
    "ROCK":"OPEN_YOUTUBE",
    "OK":"SCREENSHOT"

    }

    action=actions.get(g,"NONE")

    if action=="OPEN_BROWSER":
        webbrowser.open("https://google.com")

    if action=="PLAY_SOUND":
        os.startfile("C:\\Windows\\Media\\tada.wav")

    if action=="VOLUME_UP":
        pyautogui.press("volumeup")

    if action=="VOLUME_DOWN":
        pyautogui.press("volumedown")

    if action=="OPEN_NOTEPAD":
        os.system("notepad")

    if action=="CLOSE_WINDOW":
        pyautogui.hotkey("alt","f4")

    if action=="OPEN_YOUTUBE":
        webbrowser.open("https://youtube.com")

    if action=="SCREENSHOT":
        pyautogui.screenshot("screenshot.png")

    return action