import pyautogui as pt
import time

limit = input(" enter limit : ")
message = input(" dakhal message : ")

i = 0

time.sleep(8)

while i < int(limit):
    pt.typewrite(message)
    pt.press("enter")
    i = i + 1
