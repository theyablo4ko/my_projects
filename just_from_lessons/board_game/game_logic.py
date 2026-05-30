from characters import *




# ==================== ИГРОК ====================
class Player:
	def __init__(self, name, attack):
		self.name = name
		self.attack = attack
		self.health = 30
		self.max_health = self.health
		self.hand = []  # сюда будем класть карты
		self.board = []

	def take_damage(self, damage):
		if self.health > 0:
			self.health -= damage
			if self.health < 0:
				self.health = 0
		print(Fore.YELLOW + f"{self.name} получил {damage} урона. ХП: {self.health}")

	def add_card(self, card):
		"""Добавить карту в руку"""
		self.hand.append(card)
		print(Fore.GREEN + f"🃏 {card.name} добавлен в руку")

	def heal(self, amount):
		self.health = min(self.health+amount, self.max_health)
		print(Fore.LIGHTGREEN_EX + f'{self.name} отхилился на {amount} ХП!')


	def card_to_board(self, card):
		self.hand -= card
		self.hand.pop(card)
		self.board.append(card)
		print(Fore.YELLOW + f'Карта {card} была выброшена на стол!')



class Game:
	def __init__(self, name, is_player=False):
		self.name = name
		self.is_player = is_player

	def setup_board(self, player):
		if player.name == 'Biggest Brain in Human History': # BBHH
			player.hand = []
		else:
			player.hand = [Berserk('Яростный берсерк', 7, 12),
						   Tank('Стальной танк', 4, 25, armor=3),
						   JustGod('божек', 1, 5, blessing=1)]


	def start_turn(self, player):
		"""Вызывает on_turn_start у всех живых существ"""
		print(Fore.MAGENTA + Style.BRIGHT + "\n🔔 НАЧАЛО ХОДА — активируем способности...")
		for cr in player.hand:
			if cr.health > 0:
				cr.on_turn_start(player)
		time.sleep(0.3)

	def end_turn(self, player):
		"""Вызывает on_turn_end у всех живых существ"""
		print(Fore.MAGENTA + Style.BRIGHT + "\n🔚 КОНЕЦ ХОДА — финальные эффекты...")
		for cr in player.hand:
			if cr.health > 0:
				cr.on_turn_end(player)
		time.sleep(0.3)






# ==================== СОЗДАЁМ ПЕРСОНАЖЕЙ ====================
# Враги
supreme_orc = Creatures('Высший орчище', 10, 20)
goblin = Creatures('Гоблин-подрывник', 8, 15)
healer_enemy = Healer('Целитель врагов', 5, 10, 2)  # лечит своих

# Наши герои
our_hero = Player('Наш Герой', 10)








