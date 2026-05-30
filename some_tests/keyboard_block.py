import keyboard
import mouse

launched = True


def abc(key):
    print(key)

    if launched:
        for i in range(150):
            keyboard.block_key(i)


keyboard.on_press(abc)

keyboard.wait()
