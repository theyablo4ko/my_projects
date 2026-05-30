import mouse
import keyboard
import time

launched = False
delay = 0.02

def abc1(key):
    pass
while True:
    if keyboard.is_pressed('l'):
        launched = True
        print('старт')

    if keyboard.is_pressed('s'):
        launched = False
        print('стопе')
    time.sleep(0.1)

    while launched:
        mouse.click(button='left')
        time.sleep(delay)

keyboard.wait()