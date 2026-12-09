#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Задание 2.
# В следующих заданиях требуется реализовать абстрактный
# базовый класс, определив в нем абстрактные методы
# и свойства. Эти методы определяются в производных классах.
# Для ввода использовать вспомогательный класс Reader,
# позволяющий читать данные с клавиатуры.
# Для вывода использовать методы __str__ или __repr__.
# Вызывающая программа должна продемонстрировать все варианты
# вызова переопределенных абстрактных методов.
# Написать функцию вывода, получающую параметры базового
# класса по ссылке и демонстрирующую виртуальный вызов.
# Создать абстрактный базовый класс Triangle для представления
# треугольника с виртуальными функциями вычисления площади
# и периметра. Поля данных должны включать две стороны
# и угол между ними.
# Определить классы-наследники: прямоугольный треугольник,
# равнобедренный треугольник, равносторонний треугольник
# со своими функциями вычисления площади и периметра.

from tasks.task_2.reader.module import Reader
from tasks.task_2.triangles.module import (
    EquilateralTriangle,
    IsoscelesTriangle,
    RightTriangle,
    Triangle,
)


def print_triangle(triangle: Triangle):
    print(triangle)


def main():
    try:
        print("Прямоугольный треугольник:")
        a = Reader.read_number("Введите первый катет: ")
        b = Reader.read_number("Введите второй катет: ")
        right = RightTriangle(a, b)

        print("\nРавнобедренный треугольник:")
        a = Reader.read_number("Введите боковую сторону: ")
        angle = Reader.read_number("Введите угол между сторонами: ")
        isosceles = IsoscelesTriangle(a, angle)

        print("\nРавносторонний треугольник:")
        a = Reader.read_number("Введите сторону: ")
        equilateral = EquilateralTriangle(a)

    except ValueError as error:
        print("Ошибка:", error)
        return

    triangles = [right, isosceles, equilateral]

    print("\nРезультаты вычислений:")

    for triangle in triangles:
        print()
        print_triangle(triangle)


if __name__ == "__main__":
    main()
