from colorama import init, Fore, Style
import time

init(autoreset=True)


# ==================== БАЗОВЫЙ КЛАСС ====================
class Creatures:
    def __init__(self, name, attack, health):
        self.name = name
        self.attack = attack
        self._health = health
        self.max_health = health


    def __str__(self):
        return  Fore.LIGHTBLACK_EX + Style.BRIGHT + '='*55 + f'\nMade by theyablo4ko, supported by the Chinese Party.\nWith love to our neighbors\n' + Fore.YELLOW + f'Name: {self.name}\n'+ Fore.RED + f'Attack: {self.attack}\n'+ Fore.GREEN + f'Health: {self.health}\n'


    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, new_health):
        if new_health < 0:
            self._health = 0
        elif new_health > self.max_health:
            self._health = self.max_health
        else:
            self._health = new_health
        print(Fore.LIGHTBLUE_EX + f'Новое здоровье {self.name} составляет: {self._health}!')

    def attack_character(self, target):
        if self.health <= 0:
            print(Fore.LIGHTBLACK_EX + f"{self.name} мёртв и не может атаковать :(")
            return
        target.take_damage(self.attack)
        print(Fore.YELLOW + f"{self.name} ударил {target.name} и нанёс {self.attack} урона.")

    def take_damage(self, damage):
        self.health -= damage
        print(Fore.YELLOW + f"{self.name} получил {damage} урона. Осталось ХП: {self.health}")
        if self.health == 0:
            print(Fore.RED + Style.BRIGHT + f'💀 {self.name} пал. Press F, помянем.')
            return True
        return False

    def on_turn_start(self):
        # по умолчанию ничего не делаем
        pass

    def on_turn_end(self, target=None):
        # по умолчанию ничего не делаем
        pass


# ==================== ДРУЗЬЯ ====================
class Healer(Creatures):
    def __init__(self, name, attack, health, heal_amount):
        super().__init__(name, attack, health)
        self.heal_amount = heal_amount

    def __str__(self):
        return super().__str__() + Fore.BLUE + f'\nSpecial ability: может исцелять своих союзников\n' + '='*55

    def on_turn_end(self, target=None):
        if target.health > 0 and self._health > 0:
            target.health += self.heal_amount
            print(Fore.BLUE + Style.BRIGHT + f'✨ {target.name} исцелён на {self.heal_amount} ХП!')


class JustGod(Creatures):
    def __init__(self, name, attack, health, blessing):
        super().__init__(name, attack, health)
        self.blessing = blessing

    def __str__(self):
        return super().__str__() + Fore.BLUE + f'\nSpecial ability: +1 к ХП и урону каждый раунд\n' + '='*55

    def on_turn_end(self, target=None):
        if self.health > 0:
            target.attack += 1
            target.health += 1
            print(Fore.YELLOW + Style.BRIGHT + f'⚡ Небеса благоволят {target.name}! +1 к урону и ХП')


class Berserk(Creatures):
    """Берсерк — чем меньше ХП, тем сильнее бьёт"""
    def on_turn_start(self):
        if self.health > 0 and self.health < self.max_health * 0.5:
            old_attack = self.attack
            self.attack += 3
            print(Fore.RED + Style.BRIGHT + f'🩸 {self.name} в ярости! Атака +3 (было {old_attack}, стало {self.attack})')

    def __str__(self):
        return super().__str__() + Fore.BLUE + f'\nSpecial ability: чем меньше ХП, тем сильнее бьёт\n' + '='*55


    def on_turn_end(self, target=None):
        # в конце хода немного успокаивается
        if self.attack > 5:
            self.attack -= 1
            print(Fore.LIGHTBLACK_EX + f'{self.name} выдыхает... Атака -1')
#
#
class Tank(Creatures):
    """Танк — получает меньше урона"""
    def __init__(self, name, attack, health, armor):
        super().__init__(name, attack, health)
        self.armor = armor

    def __str__(self):
        return super().__str__() + Fore.BLUE + f'\nSpecial ability: получает меньше урона\n' + '='*55

    def take_damage(self, damage):
        real_damage = max(1, damage - self.armor)  # броня снижает урон, но минимум 1
        print(Fore.CYAN + f'🛡️ Броня {self.name} поглотила {damage - real_damage} урона')
        return super().take_damage(real_damage)

    def on_turn_start(self):
        if self.health > 0:
            print(Fore.CYAN + f'🛡️ {self.name} занимает оборонительную позицию')












