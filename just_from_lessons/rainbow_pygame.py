import pygame
import time

# ---Инциализация---
pygame.init()
# ---Создание окна---
screen = pygame.display.set_mode((1600, 1200))
# ---Главный игровой цикл---

clock = pygame.time.Clock()
red = 0
green = 0
blue = 0
grade = 0.1
mode = 1
count = 1
fps = 5


colors_list = [[255, 120, 0],
               [120, 240, 70],
               [30, 160, 11],
               [124, 40, 106],
               [83, 214, 100],
               [11, 36, 237],
               [247, 245, 45]]

current_id = 0

R = colors_list[0][0]
G = colors_list[0][1]
B = colors_list[0][2]

last_color = colors_list[1]
current_color = [0, 0, 0]
step_per_tick = [0, 0, 0]

run = True
while run:
    print(step_per_tick)
    for i in range(fps):
        # print((R, G, B), step_per_tick)
        screen.fill((R, G, B))
        pygame.display.update()
        R += step_per_tick[0]
        G += step_per_tick[1]
        B += step_per_tick[2]
        if R >= 255 or R <= 0 or G >= 255 or G <= 0 or B >= 255 or B <= 0:
            step_per_tick = [0, 0, 0]
            print(current_id, current_id % len(colors_list))
            R, G, B = colors_list[current_id % len(colors_list)][0], colors_list[current_id % len(colors_list)][1], \
            colors_list[current_id % len(colors_list)][2]
            break

        clock.tick(fps)


    else:
        step_per_tick = [0, 0, 0]

    for e in pygame.event.get():
        if e.type == pygame.MOUSEBUTTONDOWN:  # нажатие пробела или клика мыши для поднятия bird
            if e.button == 1:  #
                print('lbm')

                current_id -= 1
                current_color = colors_list[current_id % len(colors_list)]
                print('i can do always! (+1)' + '    ' + str(current_id % len(colors_list) + 1) + '')
                last_color = colors_list[(current_id + 1) % len(colors_list)]  # 7

                for i in range(0, 3):
                    step_per_tick[i] = (last_color[i] - current_color[i]) / -60

            if e.button == 3:
                print('rbm')

                current_id += 1
                current_color = colors_list[current_id % len(colors_list)]
                last_color = colors_list[(current_id - 1) % len(colors_list)]
                for i in range(0, 3):
                    step_per_tick[i] = (last_color[i] - current_color[i]) / -60
                # print(step_per_tick, last_color, current_color)

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                print('space pressed')
        if e.type == pygame.QUIT:
            run = False

# ---Закрытие всех модулей Pygame---
pygame.quit()