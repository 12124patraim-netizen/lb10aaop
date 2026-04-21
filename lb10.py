from abc import ABC, abstractmethod

# 1. БАЗОВИЙ КЛАС (Абстрактний клас із шаблонним методом)
class GameAI(ABC):
    
    # Шаблонний метод, який визначає загальний алгоритм ходу
    def turn(self):
        print(f"\n=== Хід раси: {self.__class__.__name__} ===")
        self.collect_resources()
        self.build_structures()
        self.build_units()
        self.attack()

    # Спільний крок для більшості рас
    def collect_resources(self):
        print("Збір базових ресурсів (золото, дерево).")

    # Абстрактні кроки, які кожна раса реалізує по-своєму
    @abstractmethod
    def build_structures(self):
        pass

    @abstractmethod
    def build_units(self):
        pass

    @abstractmethod
    def attack(self):
        pass

# 2. КОНКРЕТНІ РЕАЛІЗАЦІЇ (Підкласи для кожної раси)

class OrcsAI(GameAI):
    def build_structures(self):
        print("Будівництво: спорудження бараків та таборів.")
        
    def build_units(self):
        print("Створення юнітів: найм великої кількості дешевої піхоти.")
        
    def attack(self):
        print("Дія: масовий, агресивний напад на найближчого ворога!")


class HumansAI(GameAI):
    def build_structures(self):
        print("Будівництво: зведення міцних стін, веж та замків (активний захист).")
        
    def build_units(self):
        print("Створення юнітів: тренування збалансованої армії (лучники, кіннота).")
        
    def attack(self):
        print("Дія: обережний тактичний маневр та захист позицій.")


class MonstersAI(GameAI):
    # Монстри відрізняються, тому перевизначаємо навіть спільний крок
    def collect_resources(self):
        print("Збір ресурсів: монстри нічого не збирають.")

    def build_structures(self):
        print("Будівництво: відсутнє (монстри не вміють будувати).")
        
    def build_units(self):
        print("Створення юнітів: поява нових особин у лігві.")
        
    def attack(self):
        print("Дія: хаотичний напад на будь-кого, хто зайшов на їхню територію.")

# 3. КЛІЄНТСЬКИЙ КОД

if __name__ == "__main__":
    # Ініціалізуємо штучний інтелект для різних рас
    orcs = OrcsAI()
    humans = HumansAI()
    monsters = MonstersAI()

    # Симулюємо ігровий цикл (один хід для кожної раси)
    orcs.turn()
    humans.turn()
    monsters.turn()