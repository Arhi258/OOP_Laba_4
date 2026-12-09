#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Общее задание.
# В некой игре стратегии есть солдаты и герои.
# У всех есть свойство, содержащее уникальный номер объекта,
# и свойство, в котором хранится принадлежность команде.
# У солдат есть метод «иду за героем», который в качестве
# аргумента принимает объект типа «герой».
# У героев есть метод увеличения собственного уровня.

from tasks.task_0.characters.module import Hero, Soldier


def main():
    hero_1 = Hero("Красные")
    hero_2 = Hero("Синие")

    soldier_1 = Soldier("Красные")
    soldier_2 = Soldier("Синие")

    print("Герой 1:", hero_1.id, hero_1.team)
    print("Герой 2:", hero_2.id, hero_2.team)
    print("Солдат 1:", soldier_1.id, soldier_1.team)
    print("Солдат 2:", soldier_2.id, soldier_2.team)

    soldier_1.follow(hero_1)
    soldier_2.follow(hero_2)

    print("\nСолдат 1 следует за героем:", soldier_1.hero.id)
    print("Солдат 2 следует за героем:", soldier_2.hero.id)

    print("\nНачальный уровень героя 1:", hero_1.level)

    hero_1.level_up()

    print("Уровень после повышения:", hero_1.level)


if __name__ == "__main__":
    main()
