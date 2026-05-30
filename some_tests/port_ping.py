import os

for i in range(30):
    os.fsencode(os.system(f'ping 192.168.0.{i}'))
