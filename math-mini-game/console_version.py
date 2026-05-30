import game_logic
from colorama import *
import os
import psutil
import time as t
import sys

# Условные импорты для разных ОС
if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios
    import select

init()


# ==================== ФУНКЦИИ ДЛЯ ОТРИСОВКИ ====================

def draw_timer_bar(time_left, max_time=10):
	bar_length = 40
	filled = int((time_left / max_time) * bar_length)
	bar = '█' * filled + '░' * (bar_length - filled)
	return bar


def move_cursor(line, column=1):
	print(f'\033[{line};{column}H', end='', flush=True)


def clear_line(line):
	move_cursor(line)
	print('\033[K', end='', flush=True)


def draw_static_interface(title, example, max_time):
	os.system('cls' if os.name == 'nt' else 'clear')

	print(Style.BRIGHT + Fore.CYAN + "=" * 60)
	print(Style.BRIGHT + Fore.CYAN + title.center(60))
	print(Style.BRIGHT + Fore.CYAN + "=" * 60 + Style.RESET_ALL)
	print()

	print(Fore.YELLOW + "┌" + "─" * 58 + "┐")
	print(Fore.YELLOW + "│" + Style.BRIGHT + Fore.WHITE + "  Пример:".ljust(
		10) + Style.RESET_ALL + Fore.WHITE + example.center(45) + Fore.YELLOW + "│")
	print(Fore.YELLOW + "└" + "─" * 58 + "┘" + Style.RESET_ALL)
	print()

	timer_bar = draw_timer_bar(max_time, max_time)
	print(Fore.RED + "┌" + "─" * 58 + "┐")
	print(Fore.RED + "│" + Style.BRIGHT + "  Время:".ljust(10) + Style.RESET_ALL + f" {timer_bar} " + Fore.YELLOW + "│")
	print(Fore.RED + "└" + "─" * 58 + "┘" + Style.RESET_ALL)
	print()

	print(Fore.MAGENTA + f"  ⏱ Осталось секунд: {max_time:.1f} / {max_time}" + Style.RESET_ALL)
	print()

	print(Fore.GREEN + "┌" + "─" * 58 + "┐")
	print(Fore.GREEN + "│" + Style.BRIGHT + "  Ваш ответ:".ljust(15) + Style.RESET_ALL + Fore.WHITE + " _".ljust(
		42) + Fore.GREEN + "│")
	print(Fore.GREEN + "└" + "─" * 58 + "┘" + Style.RESET_ALL)
	print()

	return 8, 12, 15  # строки: таймер-полоска, таймер-число, поле ввода


def update_timer_display(line_bar, line_num, time_left, max_time):
	move_cursor(line_bar)
	timer_bar = draw_timer_bar(time_left, max_time)
	print(Fore.RED + "│" + Style.BRIGHT + "  Время:".ljust(10) + Style.RESET_ALL + f" {timer_bar} " + Fore.YELLOW + "│")
	print(Fore.RED + "└" + "─" * 58 + "┘" + Style.RESET_ALL + '\033[K')

	move_cursor(line_num)
	print(Fore.MAGENTA + f"  ⏱ Осталось секунд: {time_left:.1f} / {max_time}" + Style.RESET_ALL + '\033[K')


# ==================== ВВОД С ТАЙМЕРОМ (посимвольный) ====================

def get_char_non_blocking():
	"""Получает один символ без блокировки"""
	if os.name == 'nt':  # Windows
		if msvcrt and msvcrt.kbhit():
			return msvcrt.getch().decode('utf-8', errors='ignore')
	else:  # Linux/Mac
		fd = sys.stdin.fileno()
		old_settings = termios.tcgetattr(fd)
		try:
			tty.setraw(sys.stdin.fileno())
			if select.select([sys.stdin], [], [], 0.01)[0]:
				return sys.stdin.read(1)
		finally:
			termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
	return None


def timed_input_with_display(line_input, max_time=10):
	"""Посимвольный ввод с отображением в нужном месте"""
	answer = ""
	start_time = t.time()
	input_line = line_input + 1  # Строка внутри рамки где вводить

	while True:
		elapsed = t.time() - start_time
		time_left = max(0, max_time - elapsed)

		# Проверяем ввод
		char = get_char_non_blocking()
		if char:
			if char == '\r' or char == '\n':  # Enter
				return answer, time_left
			elif char == '\x08' or char == '\x7f':  # Backspace
				if answer:
					answer = answer[:-1]
					# Перерисовываем поле
					move_cursor(input_line)
					print(Fore.GREEN + "│" + Style.BRIGHT + "  Ваш ответ:".ljust(
						15) + Style.RESET_ALL + Fore.WHITE + f" {answer}_".ljust(42) + Fore.GREEN + "│" + '\033[K')
			elif char == '\x1b':  # Escape
				return None, 0
			elif len(char) == 1 and char.isprintable():
				answer += char
				# Перерисовываем поле с новой буквой
				move_cursor(input_line)
				print(Fore.GREEN + "│" + Style.BRIGHT + "  Ваш ответ:".ljust(
					15) + Style.RESET_ALL + Fore.WHITE + f" {answer}_".ljust(42) + Fore.GREEN + "│" + '\033[K')

		# Если время вышло
		if time_left <= 0:
			print('\n' + Fore.RED + "⏰ ВРЕМЯ ВЫШЛО!" + Style.RESET_ALL, flush=True)
			t.sleep(1)
			return None, 0

		# Обновляем таймер каждые 0.05 сек
		t.sleep(0.05)


# ==================== ОСНОВНОЙ КОД ====================

correct_answer = 0
wrong_answer = 0
round_num = 1
row_correct = 0
game = True
MAX_TIME = 10
TITLE = "🧮 MATH MINI GAME 🧮"

difficulty = game_logic.load_difficulty('difficulty.txt')

print(Style.BRIGHT + Fore.GREEN + "Это простая математическая игра!")
print(Style.BRIGHT + Fore.GREEN + "Отвечайте быстро - на каждый пример есть 10 секунд!")
print(Style.BRIGHT + Fore.GREEN + "Ответ должен быть целым числом (без точек)")
print(
	Style.BRIGHT + Fore.GREEN + f"Сложность: операции={difficulty['operations_num']}, числа=[{difficulty['spread_min']}, {difficulty['spread_max']}]")
print()
input("Нажмите Enter для начала...")

while game:
	spread = [difficulty['spread_min'], difficulty['spread_max']]

	example = game_logic.choice_a_exmaple(
		operations_num=difficulty['operations_num'],
		spread_between_numbers=spread
	)

	# Рисуем интерфейс
	line_bar, line_num, line_input = draw_static_interface(TITLE, example[0], MAX_TIME)

	# Ввод с таймером
	answer, time_left = timed_input_with_display(line_input, MAX_TIME)

	# Проверяем ответ
	if answer is None:
		wrong_answer += 1
		row_correct = 0
		print(Fore.RED + f"Правильный ответ: {example[1]}" + Style.RESET_ALL)
		t.sleep(2)
	elif answer == 'exit':
		game = False
		print(f"\n{Fore.CYAN}=== ИГРА ОКОНЧЕНА ==={Style.RESET_ALL}")
		print(f"{Fore.GREEN}Правильно: {correct_answer} | Всего раундов: {round_num}{Style.RESET_ALL}")
		print(f"{Fore.RED}Неправильно: {wrong_answer}{Style.RESET_ALL}")
		game_logic.save_difficulty(difficulty, 'difficulty.txt')
	elif answer.isdigit() or (answer.startswith('-') and answer[1:].isdigit()):
		if int(answer) == example[1]:
			correct_answer += 1
			row_correct += 1
			print(Fore.GREEN + f"\n✅ ПРАВИЛЬНО! (+{time_left:.1f} сек бонуса)" + Style.RESET_ALL)
			if row_correct >= 5:
				row_correct = 0
				difficulty = game_logic.increase_difficulty(difficulty)
				print(
					Fore.YELLOW + f"🔥 СЛОЖНОСТЬ ПОВЫШЕНА! ({difficulty['operations_num']} опер., [{difficulty['spread_min']}, {difficulty['spread_max']}])" + Style.RESET_ALL)
			t.sleep(1.5)
		else:
			wrong_answer += 1
			row_correct = 0
			print(Fore.RED + f"\n❌ НЕВЕРНО! Правильный ответ: {example[1]}" + Style.RESET_ALL)
			t.sleep(2)
	else:
		print(Fore.RED + "\n⚠️  Неверный ввод! Введите число." + Style.RESET_ALL)
		round_num -= 1
		t.sleep(1.5)

	round_num += 1