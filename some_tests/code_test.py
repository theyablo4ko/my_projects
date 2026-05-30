import os

def reboot():
    os_name = platform.system()
    if os_name == "Windows":
        os.system("shutdown /s /t 1")
    elif os_name == "Darwin":
        os.system("sudo shutdown -r now")
    elif os_name == "Linux":
        os.system("sudo reboot")