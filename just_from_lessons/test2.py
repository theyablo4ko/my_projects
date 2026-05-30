import pygame
from pygame import *
from random import *


def collide_mask_rect(left, right):
    xoffset = right.rect[0] - left.rect[0]
    yoffset = right.rect[1] - left.rect[1]
    try:
        leftmask = left.mask
    except AttributeError:
        leftmask = pygame.mask.Mask(left.size, True)
    try:
        rightmask = right.mask
    except AttributeError:
        rightmask = pygame.mask.Mask(right.size, True)
    return leftmask.overlap(rightmask, (xoffset, yoffset))


pygame.init()
screen = pygame.display.set_mode((1600, 1200))
ezh = pygame.image.load('ezh.png').convert_alpha()
ezh_mask = pygame.mask.from_surface(ezh)
dota_pause = pygame.image.load('dota_pause.png').convert_alpha()
pause_rect = dota_pause.get_rect(center=(800, 600))

pygame.display.set_caption('fluppy еж')

screen_height = screen.get_height()
screen_width = screen.get_width()

# Координаты столбов
h_down = 0
h_min = 100
h_max = screen_height - h_min
step = 200
h_bird = 100
h_to_fly = h_bird * 5
h_last = 500
pillar_coords = [
    [[900, 0, 200, 594], [900, 1094, 200, 106]],  # first pillar
    [[1500, 0, 200, 529], [1500, 1029, 200, 371]],  # second pillar
    [[2100, 0, 200, 569], [2100, 1069, 200, 331]]  # third pillar
]

# Цвета фона: утро → день → вечер → ночь → (автоматически обратно к утру)
colors_list = [
    [235, 117, 39],  # morning (тёплый оранжевый)
    [12, 238, 246],  # day (ярко-голубой)
    [235, 117, 39],  # evening (тот же, что и утро — можно заменить на красный, если хочешь)
    [0, 0, 0]  # night (чёрный)
]

# Игровые переменные
clock = pygame.time.Clock()
ezh_y = 500
ezh_velocity = 0
gravity = 0.5
jump_strength = -10
lose = False
run = True

while run:
    # === ЦИКЛИЧЕСКАЯ СМЕНА ФОНА: утро → день → вечер → ночь → утро... за 15 секунд ===
    CYCLE_DURATION = 20
    num_colors = len(colors_list)

    if num_colors == 0:
        current_color = [0, 0, 0]
    elif num_colors == 1:
        current_color = colors_list[0]
    else:
        elapsed = pygame.time.get_ticks() / 1000.0  # время в секундах
        cycle_time = elapsed % CYCLE_DURATION  # зацикленное время
        time_per_transition = CYCLE_DURATION / num_colors
        segment = int(cycle_time // time_per_transition)
        local_time = cycle_time % time_per_transition
        t = local_time / time_per_transition  # от 0.0 до 1.0

        start_color = colors_list[segment % num_colors]
        end_color = colors_list[(segment + 1) % num_colors]

        r = int(start_color[0] + (end_color[0] - start_color[0]) * t)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * t)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * t)
        current_color = [r, g, b]

    screen.fill(current_color)

    if not lose:
        # Физика ежа
        ezh_velocity += gravity
        ezh_y += ezh_velocity

        # Ограничение по земле
        if ezh_y > 1027:
            ezh_y = 1027
            ezh_velocity = 0

        ezh_rect = pygame.Rect(200, ezh_y, 200, 173)

        # Отрисовка и обработка столбов
        for pillar in range(3):
            pillar_up = pygame.draw.rect(screen, (255, 255, 0), pillar_coords[pillar][0])
            pillar_down = pygame.draw.rect(screen, (255, 255, 0), pillar_coords[pillar][1])


            # Вспомогательные классы для коллизий
            class EzhObject:
                def __init__(self):
                    self.rect = ezh_rect
                    self.mask = ezh_mask
                    self.size = ezh.get_size()


            class PillarObject:
                def __init__(self, rect):
                    self.rect = rect
                    self.size = (rect.width, rect.height)
                    self.mask = pygame.mask.Mask(self.size, True)


            ezh_obj = EzhObject()
            pillar_up_obj = PillarObject(pillar_up)
            pillar_down_obj = PillarObject(pillar_down)

            # Проверка столкновений
            if collide_mask_rect(ezh_obj, pillar_up_obj) or collide_mask_rect(ezh_obj, pillar_down_obj):
                lose = True
                print('Collision detected! Game over')

            # Перемещение столбов
            if pillar_coords[pillar][0][0] < -200:
                h_down = randint(max(h_min, h_last - step), min(600, h_last + step))
                new_x = 1600
                pillar_up_coords = [new_x, 0, 200, h_down]
                pillar_down_coords = [new_x, h_down + h_to_fly, 200, screen_height - (h_down + h_to_fly)]
                pillar_coords[pillar] = [pillar_up_coords, pillar_down_coords]
                h_last = h_down
            else:
                pillar_coords[pillar][0][0] -= 5
                pillar_coords[pillar][1][0] = pillar_coords[pillar][0][0]

        # Отрисовка ежа поверх всего
        screen.blit(ezh, ezh_rect)

    else:
        # Экран проигрыша
        screen.blit(dota_pause, pause_rect)

    # Обновление экрана
    pygame.display.update()

    # Обработка событий
    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                if lose:
                    # Рестарт игры
                    lose = False
                    ezh_y = 500
                    ezh_velocity = 0
                    pillar_coords = [
                        [[900, 0, 200, 594], [900, 1094, 200, 106]],
                        [[1500, 0, 200, 529], [1500, 1029, 200, 371]],
                        [[2100, 0, 200, 569], [2100, 1069, 200, 331]]
                    ]
                else:
                    # Прыжок
                    ezh_velocity = jump_strength
        elif e.type == pygame.QUIT:
            run = False

    # 60 FPS
    clock.tick(60)

pygame.quit()