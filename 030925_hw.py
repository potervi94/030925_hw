# -*- coding: utf-8 -*-
# Курс: AI+Python
# Модуль 11. ООП
# Тема: ООП. Частина 5
#  Завдання 1
# Створіть клас Pet з атрибутами
#  name – ім’я тварини
#  satiety – рівень ситості(від 0 до 100, за замовчуванням 50)
#  energy – рівень енергії (від 0 до 100, за замовчуванням 50)
# Методи:
#  sleep() – збільшує energy до 100
#  eat(food_amont) – їсть, збільшує satiety на food_amount
#  play(activity_level) – абстрактний метод
#  make_sound() – просто pass
# Створіть клас Cat
# Методи:
#  play(activity_level) – якщо satiety > 60, зменшує energy на
# 2*acticity_level та satiety на acticity_level
#  make_sound() – виводить ‘Мяу’
#  catch_mouse() – якщо  energy > 30, ловить мишу. Якщо
# satiety > 40, то грається з мишею, інакше їсть
# Створіть клас Dog
# Методи:
#  play(activity_level) – якщо satiety > 15, зменшує energy на
# acticity_level//2 та satiety на acticity_level//2
#  make_sound() – виводить ‘Гав’
#  fetch_ball() – ловить м’яча якщо satiety>10, зменшує
# energy на 5

from abc import ABC, abstractmethod
from typing import Any


class Pet(ABC):
    def __init__(self, name: str, satiety: int = 50, energy: int = 50) -> None:
        self.name = name
        # безпечна ініціалізація. Спершу задаємо базові self._satiety/self._energy,
        # потім присвоюємо через властивості, щоб спрацювала валідація.
        # Це запобігає ситуаціям, коли під час **init** сеттер звернеться до ще неіснуючого поля.
        self._satiety = 0
        self._energy = 0
        # Ініціалізація через сеттери, щоб спрацювало обмеження діапазону
        self.satiety = satiety
        self.energy = energy

    # Властивість energy з контролем (0..100) і приведенням до int
    @property
    def energy(self) -> int:
        return self._energy

    @energy.setter
    def energy(self, value: int) -> None:
        v = int(value)
        self._energy = 0 if v < 0 else 100 if v > 100 else v

    # Властивість satiety з контролем (0..100) і приведенням до int
    @property
    def satiety(self) -> int:
        return self._satiety

    @satiety.setter
    def satiety(self, value: int) -> None:
        v = int(value)
        self._satiety = 0 if v < 0 else 100 if v > 100 else v

    def sleep(self) -> None:
        """Заряджає енергію до 100."""
        self.energy = 100

    def eat(self, food_amount: int) -> None:
        """Збільшує ситість на food_amount (з обмеженням до 100)."""
        try:
            delta = int(food_amount)
        except (TypeError, ValueError):
            raise ValueError("food_amount має бути цілим числом")
        self.satiety = self.satiety + delta

    @abstractmethod
    def play(self, activity_level: int) -> None:
        """Абстрактний метод гри."""
        ...

    def make_sound(self) -> None:
        """Базова реалізація (нічого не робить)."""
        pass

    def _consume(self, energy_delta: int = 0, satiety_delta: int = 0) -> None:
        """Допоміжний метод безпеки для зміни енергії/ситості (клампінг у сеттерах)."""
        self.energy = self.energy + energy_delta
        self.satiety = self.satiety + satiety_delta

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, satiety={self.satiety}, energy={self.energy})"


class Cat(Pet):
    def play(self, activity_level: int) -> None:
        """Гра: якщо ситість > 60, витрачає 2*activity_level енергії і activity_level ситості."""
        lvl = int(activity_level)
        if self.satiety > 60:
            self._consume(energy_delta=-(2 * lvl), satiety_delta=-lvl)
        # Якщо ситість ≤ 60, кіт занадто голодний — нічого не робить.

    def make_sound(self) -> None:
        print("Мяу")

    def catch_mouse(self) -> None:
        """Ловить мишу, якщо енергія > 30. Якщо ситість > 40 — грається, інакше — їсть."""
        if self.energy > 30:
            print(f"{self.name} впіймав(ла) мишу!")
            if self.satiety > 40:
                print(f"{self.name} грається з мишею.")
                # Невелика втома від гри (не обов'язково, але логічно)
                self._consume(energy_delta=-5)
            else:
                print(f"{self.name} з'їв(ла) мишу.")
                # Підвищимо ситість, обмежуючись 100
                self.eat(20)
                # І трохи енергії витрачено на процес
                self._consume(energy_delta=-5)
        else:
            print(f"{self.name} занадто втомився(лась), щоб ловити мишей.")


class Dog(Pet):
    def play(self, activity_level: int) -> None:
        """Гра: якщо ситість > 15, витрачає activity_level//2 енергії і стільки ж ситості."""
        lvl = int(activity_level)
        if self.satiety > 15:
            cost = lvl // 2
            self._consume(energy_delta=-cost, satiety_delta=-cost)
        # Якщо ситість ≤ 15 — занадто голодний, щоб гратись.

    def make_sound(self) -> None:
        print("Гав")

    def fetch_ball(self) -> None:
        """Апорт: ловить м'яч, якщо ситість > 10, зменшує енергію на 5."""
        if self.satiety > 10:
            print(f"{self.name} приніс(ла) м'яч!")
            self._consume(energy_delta=-5)
        else:
            print(f"{self.name} занадто голодний(а), щоб бігати за м'ячем.")

if __name__ == "__main__":
    # Перевірка для котів
    print("=== Коти ===")
    cat1 = Cat("Мурчик", satiety=70, energy=80)
    cat2 = Cat("Сніжок", satiety=35, energy=25)

    print("Початкові стани:")
    print(cat1)
    print(cat2)

    print("\nЗвуки:")
    cat1.make_sound()
    cat2.make_sound()

    print("\nГра (activity_level=10):")
    cat1.play(10)  # має витратити 20 енергії та 10 ситості (бо satiety > 60)
    cat2.play(10)  # занадто голодний (satiety <= 60), змін не буде
    print(cat1)
    print(cat2)

    print("\nЛовля миші:")
    cat1.catch_mouse()  # достатньо енергії, вирішує що робити за ситістю
    cat2.catch_mouse()  # може бути замало енергії
    print(cat1)
    print(cat2)

    print("\nЇжа та сон:")
    cat2.eat(30)  # підвищить ситість
    cat2.sleep()  # енергія до 100
    print(cat2)

    # Перевірка для собак
    print("\n=== Собаки ===")
    dog1 = Dog("Барс", satiety=40, energy=60)
    dog2 = Dog("Рекс", satiety=12, energy=50)

    print("Початкові стани:")
    print(dog1)
    print(dog2)

    print("\nЗвуки:")
    dog1.make_sound()
    dog2.make_sound()

    print("\nГра (activity_level=9):")
    dog1.play(9)   # витратить по 9//2 = 4 з енергії та ситості
    dog2.play(9)   # занадто голодний (satiety <= 15), змін не буде
    print(dog1)
    print(dog2)

    print("\nАпорт:")
    dog1.fetch_ball()  # має спрацювати і зменшити енергію на 5
    dog2.fetch_ball()  # може бути замало ситості
    print(dog1)
    print(dog2)

    print("\nДогодовуємо та відпочинок:")
    dog2.eat(20)
    dog2.sleep()
    print(dog2)