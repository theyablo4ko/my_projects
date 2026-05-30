import random

# Константы вынесены наверх, чтобы не хардкодить в функциях
SUITS = ['♠', '♥', '♦', '♣']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']


def create_deck():
	"""Создаёт и перемешивает колоду из строк вида 'A♠', '10♥' и т.д."""
	deck = []
	for suit in SUITS:
		for rank in RANKS:
			deck.append(rank + suit)
	random.shuffle(deck)
	return deck


def get_value(card):
	"""Возвращает числовое значение одной карты."""
	# Последний символ - масть, отрезаем его
	rank = card[:-1]
	if rank in ['J', 'Q', 'K']:
		return 10
	elif rank == 'A':
		return 11
	return int(rank)


def calc_score(hand):
	"""Считает сумму очков в руке, учитывая гибкость тузов."""
	score = 0
	aces = 0
	for c in hand:
		v = get_value(c)
		score += v
		if v == 11:
			aces += 1

	# Если перебор и есть тузы, меняем 11 -> 1 по очереди
	while score > 21 and aces > 0:
		score -= 10
		aces -= 1
	return score


def show(name, hand, hide=False):
	"""Выводит руку на экран. hide=True скрывает первую карту."""
	if hide:
		print(f"{name}: [??], {', '.join(hand[1:])}")
	else:
		print(f"{name}: {', '.join(hand)} ({calc_score(hand)})")


def game():
	balance = 100
	print("🃏 Блекджек! Твой начальный баланс: 100")

	while balance > 0:
		print("\n" + "=" * 39)

		# --- 1. Ввод ставки ---
		while True:
			try:
				print(f"💳 Баланс: {balance}")
				bet = int(input("💰 Сделай ставку: "))
				if 0 < bet <= balance:
					break
				print("⚠️ Неверная сумма или не хватает денег.")
			except ValueError:
				print("⚠️ Введи целое число.")

		balance -= bet  # сразу списываем ставку, чтобы не считать дважды
		deck = create_deck()
		p_hand = [deck.pop(), deck.pop()]
		d_hand = [deck.pop(), deck.pop()]

		print("\n📤 Раздача:")
		show("Дилер", d_hand, hide=True)
		show("Игрок", p_hand)

		# --- 2. Проверка мгновенного блекджека ---
		if calc_score(p_hand) == 21:
			print("🎉 БЛЕКДЖЕК! Выплата 3 к 2.")
			print(f"💳 Баланс: {balance}")
			balance += int(bet * 2.5)
			bet = 0  # ставка уже отработала
			continue

		# --- 3. Ход игрока ---
		while True:
			choice = input("🎮 Действие (put - взять, stop - стоп): ").strip().lower()
			if choice == 'put':
				p_hand.append(deck.pop())
				show("Игрок", p_hand)
				if calc_score(p_hand) > 21:
					print("💥 Перебор! Ставка сгорела.")
					bet = 0
					break
			elif choice == 'stop':
				break
			else:
				print("⚠️ Введи 'put' или 'stop'.")

		if bet == 0:  # игрок перебрал, раунд окончен
			print(f"💳 Баланс: {balance}")
			if input("🔄 Играть ещё? (y/n): ").lower() != 'y':
				break
			continue

		# --- 4. Ход дилера ---
		print("\n🤵 Дилер играет:")
		show("Дилер", d_hand)
		while calc_score(d_hand) < 17:
			d_hand.append(deck.pop())
			show("Дилер", d_hand)

		# --- 5. Сравнение и выплата ---
		ps = calc_score(p_hand)
		ds = calc_score(d_hand)

		if ds > 21:
			print("✅ Дилер перебрал! Ты выиграл.")
			balance += bet * 2
		elif ps > ds:
			print("✅ Победа!")
			balance += bet * 2
		elif ps < ds:
			print("❌ Дилер выиграл.")
		else:
			print("🤝 Ничья. Ставка возвращается.")
			balance += bet

		print(f"💳 Баланс: {balance}")
		if input("🔄 Играть ещё? (y/n): ").lower() != 'y':
			break

	print("👋 Игра окончена. Спасибо!")


if __name__ == "__main__":
	game()