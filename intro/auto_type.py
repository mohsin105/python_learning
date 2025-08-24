import pyautogui
from time import  sleep
n=int(input())
sleep(3)
for i in range(n):
    pyautogui.write('#'*(i+1),interval=0.25)
    pyautogui.press('enter')

#







