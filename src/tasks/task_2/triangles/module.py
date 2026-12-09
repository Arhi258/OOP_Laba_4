#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
from abc import ABC, abstractmethod


class Triangle(ABC):
    def __init__(self, a, b, angle):
        for value in (a, b, angle):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("Параметры должны быть числами.")

            if not math.isfinite(value):
                raise ValueError("Параметры должны быть конечными.")

        if a <= 0 or b <= 0:
            raise ValueError("Стороны должны быть положительными.")

        if not 0 < angle < 180:
            raise ValueError("Угол должен быть от 0 до 180 градусов.")

        self.a = a
        self.b = b
        self.angle = angle

    @property
    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def __str__(self):
        return (
            f"{self.name}\n"
            f"Стороны: {self.a:g}, {self.b:g}\n"
            f"Угол: {self.angle:g} градусов\n"
            f"Площадь: {self.area():.2f}\n"
            f"Периметр: {self.perimeter():.2f}"
        )


class RightTriangle(Triangle):
    def __init__(self, a, b):
        super().__init__(a, b, 90)

    @property
    def name(self):
        return "Прямоугольный треугольник"

    def area(self):
        return self.a * self.b / 2

    def perimeter(self):
        return self.a + self.b + math.hypot(self.a, self.b)


class IsoscelesTriangle(Triangle):
    def __init__(self, a, angle):
        super().__init__(a, a, angle)

    @property
    def name(self):
        return "Равнобедренный треугольник"

    def area(self):
        angle = math.radians(self.angle)

        return self.a**2 * math.sin(angle) / 2

    def perimeter(self):
        angle = math.radians(self.angle)
        base = 2 * self.a * math.sin(angle / 2)

        return 2 * self.a + base


class EquilateralTriangle(Triangle):
    def __init__(self, a):
        super().__init__(a, a, 60)

    @property
    def name(self):
        return "Равносторонний треугольник"

    def area(self):
        return self.a**2 * math.sqrt(3) / 4

    def perimeter(self):
        return 3 * self.a
