import pyautogui as pag
import time

while True:
    pag.moveTo(0,0)
    time.sleep(0.0000001) # block mouse in up left corner of momnitor


pag.FAILSAFE = False

launched = True

if launched:
    width_size = pag.getInfo()[4].width
    height_size = pag.getInfo()[4].height
    print(width_size, height_size)
    pag.tripleClick(width_size - 5, 0, 0.1, button='left')



