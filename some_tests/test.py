# import time
# import random
#
# time_to_destination = random.randint(1,10)
#
# for i in range(time_to_destination, 0, -1):
#     if i == 1:
#         print(f'Оставшееся время: 1')
#         time.sleep(1)
#         print('*бах-бабах*')
#         break
#     print(f'Оставшееся время: {str(i)}')
#     time.sleep(1)
from nt import write

# import os
#
# try:
#     script_name = "file"
#     filename = os.path.abspath(script_name)
#
#     exec(open(f'{filename}', encoding='utf-8').read())
#
# except:
#     pass



# import os
# import keyboard
# import time
# import pyautogui as pag
#
# pag.FAILSAFE = False
#
# for i in range(100):
#     pag.moveTo(0,0)
#     time.sleep(0.01)
#
#
# def abc(key):
#     print(key)
#
#     if True:
#         for i in range(150):
#             keyboard.block_key(i)
#
# keyboard.on_press(abc)
#
# keyboard.wait()




#
# import os
# import time
#
#
# def reboot():
#     os_name = platform.system()
#     if os_name == "Windows":
#         os.system("shutdown /s /t 1000")
#     elif os_name == "Darwin":
#         os.system("sudo shutdown -r now")
#     elif os_name == "Linux":
#         os.system("sudo reboot")
#
#     time.sleep(10)
#
#     os.system("shutdown /a")
#
# reboot()





# import zlib
# import requests
#
# letters = 'Съешь ещё этих мягких французских булок, да выпей же чаю' * 100000
#
# size_of_string = len(letters.encode('UTF-8'))
# print(size_of_string)
#
# archive = zlib.compress(letters.encode('UTF-8'), -1)
# size_of_archive = len(archive)
#
# print(size_of_archive)
# print()
# print(size_of_string / size_of_archive)

# size_of_archive = len(archive.encode('UTF-8'))
# print(size_of_archive)



# import keyboard
# import time
#
# time = time.time()
#
# def abc(key):
#     a = open('key_catcher', 'a')
#     a.write(str(f'{key}, {time}\n'))
#     a.close()
#
# keyboard.on_press(abc)
# keyboard.wait()


import urllib.request
from PIL import Image

urllib.request.urlretrieve(
  'https://media.geeksforgeeks.org/wp-content/uploads/20210318103632/gfg-300x300.png',
   "hihihiha.png")

img = Image.open("hihihiha.png")
img.show()
