import keyboard
import time

time = time.time()

def abc(key):
    a = open('key_catcher', 'a')
    a.write(str(f'{key}, {time}\n'))
    a.close()
    print(f'{key}, {time}')

keyboard.on_press(abc)
keyboard.wait()