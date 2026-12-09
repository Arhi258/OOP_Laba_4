#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class Man:
    def __init__(self, name, age, gender, weight):
        self.set_name(name)
        self.set_age(age)
        self.gender = gender
        self.set_weight(weight)

    def set_name(self, name):
        if not isinstance(name, str):
            raise TypeError("Имя должно быть строкой.")

        if not name.strip():
            raise ValueError("Имя не может быть пустым.")

        self.name = name

    def set_age(self, age):
        if type(age) is not int:
            raise TypeError("Возраст должен быть целым числом.")

        if age < 0:
            raise ValueError("Возраст не может быть отрицательным.")

        self.age = age

    def set_weight(self, weight):
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise TypeError("Вес должен быть числом.")

        if weight <= 0:
            raise ValueError("Вес должен быть положительным.")

        self.weight = weight

    def __str__(self):
        return (
            f"Имя: {self.name}, возраст: {self.age}, "
            f"пол: {self.gender}, вес: {self.weight} кг"
        )


class Student(Man):
    def __init__(self, name, age, gender, weight, year):
        super().__init__(name, age, gender, weight)
        self.set_year(year)

    def set_year(self, year):
        if type(year) is not int:
            raise TypeError("Год обучения должен быть целым числом.")

        if year < 1:
            raise ValueError("Год обучения должен быть положительным.")

        self.year = year

    def increase_year(self):
        self.year += 1

    def __str__(self):
        return f"{super().__str__()}, год обучения: {self.year}"
