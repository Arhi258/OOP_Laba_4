#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Задание 1.
# Составить программу с использованием иерархии классов.
# В раздел программы, начинающийся после инструкции
# if __name__ == "__main__": добавить код, демонстрирующий
# возможности разработанных классов.
# Создать класс Man (человек), с полями: имя, возраст,
# пол и вес. Определить методы переназначения имени,
# изменения возраста и изменения веса.
# Создать производный класс Student, имеющий поле года
# обучения. Определить методы переназначения и увеличения
# года обучения.

from tasks.task_1.people.module import Man, Student


def main():
    man = Man("Иван", 25, "Мужской", 75)
    student = Student("Артём", 19, "Мужской", 70, 2)

    print("Исходные данные человека:")
    print(man)

    man.set_name("Александр")
    man.set_age(26)
    man.set_weight(78)

    print("\nИзменённые данные человека:")
    print(man)

    print("\nИсходные данные студента:")
    print(student)

    student.set_name("Артемий")
    student.set_age(20)
    student.set_weight(72)
    student.set_year(3)

    print("\nИзменённые данные студента:")
    print(student)

    student.increase_year()

    print("\nПосле увеличения года обучения:")
    print(student)


if __name__ == "__main__":
    main()
