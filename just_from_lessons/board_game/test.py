import random
import time
from colorama import init, Fore, Style
from characters import Creatures, Healer, JustGod, Berserk, Tank

init(autoreset=True)


# ==================== КОЛОДА ====================
class Deck:
    def __init__(self):
        self.cards = []

    def generate(self, custom_counts=None):
        """Генерирует колоду с заданным количеством карт"""
        defaults = {
            'Berserk': 3,
            'Tank': 2,
            'JustGod': 2,
            'Healer': 1
        }
        counts = custom_counts if custom_counts else defaults

        self.cards = []
        for _ in range(counts.get('Berserk', 0)):
            self.cards.append(Berserk('Яростный берсерк', 7, 12))
        for _ in range(counts.get('Tank', 0)):
            self.cards.append(Tank('Стальной танк', 4, 25, armor=3))
        for _ in range(counts.get('JustGod', 0)):
            self.cards.append(JustGod('Божок', 1, 5, blessing=1))
        for _ in range(counts.get('Healer', 0)):
            self.cards.append(Healer('Целитель', 5, 10, heal_amount=2))

        self.shuffle()
        print(Fore.CYAN + f"📦 Колода сгенерирована! Карт в колоде: {len(self.cards)}")

    def shuffle(self):
        """Перемешивает колоду"""
        random.shuffle(self.cards)

    def draw(self, amount=1):
        """Берёт карты из колоды"""
        drawn = []
        for _ in range(amount):
            if self.cards:
                drawn.append(self.cards.pop(0))
            else:
                print(Fore.RED + "⚠️ Колода пуста!")
                break
        return drawn

    def is_empty(self):
        return len(self.cards) == 0


# ==================== ИГРОК ====================
class Player:
    def __init__(self, name, attack):
        self.name = name
        self.attack = attack
        self.health = 30
        self.max_health = self.health
        self.hand = []
        self.board = []
        self.deck = Deck()  # 🔹 Добавлена колода

    def take_damage(self, damage):
        if self.health > 0:
            self.health -= damage
            if self.health < 0:
                self.health = 0
        print(Fore.YELLOW + f"{self.name} получил {damage} урона. ХП: {self.health}")

    def add_card(self, card):
        self.hand.append(card)
        print(Fore.GREEN + f"🃏 {card.name} добавлен в руку")

    def heal(self, amount):
        self.health = min(self.health + amount, self.max_health)
        print(Fore.LIGHTGREEN_EX + f'{self.name} отхилился на {amount} ХП!')

    def card_to_board(self, card):
        """🔹 Исправлено: корректно убирает карту из руки и кладёт на стол"""
        if card in self.hand:
            self.hand.remove(card)
            self.board.append(card)
            print(Fore.YELLOW + f'🃏 Карта {card.name} была выставлена на стол!')
        else:
            print(Fore.RED + f'❌ Карты {card.name} нет в руке!')

    def draw_from_deck(self, amount=1):
        """🔹 Удобный метод для взятия карт из своей колоды"""
        if self.deck.is_empty():
            print(Fore.RED + "⚠️ Колода пуста!")
            return []
        drawn = self.deck.draw(amount)
        self.hand.extend(drawn)
        print(Fore.GREEN + f"📥 {self.name} взял {len(drawn)} карт. В руке: {len(self.hand)}")
        return drawn


# ==================== ИГРА ====================
class Game:
    def __init__(self, name, is_player=False):
        self.name = name
        self.is_player = is_player

    def setup_board(self, player):
        """Подготовка игрока: генерация колоды и стартовая рука"""
        if player.name == 'Biggest Brain in Human History':  # BBHH
            player.deck.generate(custom_counts={'Berserk': 2, 'Tank': 4, 'JustGod': 2, 'Healer': 1})
        else:
            player.deck.generate()
            player.hand = player.deck.draw(3)  # Берём 3 стартовые карты
            print(f"👋 {player.name} получил стартовую руку из {len(player.hand)} карт.")

    def start_turn(self, player):
        """🔹 Исправлено: способности активируются у существ НА СТОЛЕ"""
        print(Fore.MAGENTA + Style.BRIGHT + "\n🔔 НАЧАЛО ХОДА — активируем способности...")
        for cr in player.board:
            if cr.health > 0:
                cr.on_turn_start()  # 🔹 Убран лишний аргумент `player`
        time.sleep(0.3)

    def end_turn(self, player):
        """🔹 Исправлено: финальные эффекты для существ на столе"""
        print(Fore.MAGENTA + Style.BRIGHT + "\n🔚 КОНЕЦ ХОДА — финальные эффекты...")
        for cr in player.board:
            if cr.health > 0:
                cr.on_turn_end(player)  # Передаём игрока как цель для баффов/лечения
        time.sleep(0.3)


# ==================== СОЗДАЁМ ПЕРСОНАЖЕЙ ====================
# Враги
supreme_orc = Creatures('Высший орчище', 10, 20)
goblin = Creatures('Гоблин-подрывник', 8, 15)
healer_enemy = Healer('Целитель врагов', 5, 10, heal_amount=2)

# Наши герои
our_hero = Player('Наш Герой', 10)
computer = Player('Biggest Brain in Human History', 10)


# ==================== ТЕСТ ЗАПУСКА ====================
if __name__ == "__main__":
    game = Game("Арена")
    game.setup_board(our_hero)
    game.setup_board(computer)

    print("\n🖐️ Карты в руке:")
    for i, c in enumerate(our_hero.hand, 1):
        print(f"  {i}. {c.name} (АТК: {c.attack}, ХП: {c.health})")

    # Выкладываем первую карту на стол
    if our_hero.hand:
        our_hero.card_to_board(our_hero.hand[0])

    print("\n🛡️ Существа на столе:")
    for c in our_hero.board:
        print(f"  - {c.name} (АТК: {c.attack}, ХП: {c.health})")

    # Берём ещё 2 карты
    our_hero.draw_from_deck(2)
    print("\n✅ Конец теста. Колода работает!")