#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

import pytest

from tasks.task_2.main import print_triangle
from tasks.task_2.reader.module import Reader
from tasks.task_2.triangles.module import (
    EquilateralTriangle,
    IsoscelesTriangle,
    RightTriangle,
    Triangle,
)


def test_abstract_class():
    with pytest.raises(TypeError):
        Triangle(3, 4, 90)


def test_inheritance():
    assert isinstance(RightTriangle(3, 4), Triangle)
    assert isinstance(IsoscelesTriangle(5, 60), Triangle)
    assert isinstance(EquilateralTriangle(6), Triangle)


def test_right_triangle_area():
    triangle = RightTriangle(3, 4)

    assert triangle.area() == pytest.approx(6)


def test_right_triangle_perimeter():
    triangle = RightTriangle(3, 4)

    assert triangle.perimeter() == pytest.approx(12)


def test_isosceles_triangle_area():
    triangle = IsoscelesTriangle(5, 90)

    assert triangle.area() == pytest.approx(12.5)


def test_isosceles_triangle_perimeter():
    triangle = IsoscelesTriangle(5, 90)

    assert triangle.perimeter() == pytest.approx(10 + math.sqrt(50))


def test_equilateral_triangle_area():
    triangle = EquilateralTriangle(6)

    assert triangle.area() == pytest.approx(9 * math.sqrt(3))


def test_equilateral_triangle_perimeter():
    triangle = EquilateralTriangle(6)

    assert triangle.perimeter() == pytest.approx(18)


def test_triangle_properties():
    triangle = EquilateralTriangle(6)

    assert triangle.a == 6
    assert triangle.b == 6
    assert triangle.angle == 60
    assert triangle.name == "Равносторонний треугольник"


def test_polymorphism():
    triangles = [
        RightTriangle(3, 4),
        IsoscelesTriangle(5, 90),
        EquilateralTriangle(6),
    ]

    areas = [triangle.area() for triangle in triangles]

    assert areas == pytest.approx([6, 12.5, 9 * math.sqrt(3)])


def test_invalid_side():
    with pytest.raises(ValueError):
        RightTriangle(-3, 4)


def test_invalid_angle():
    with pytest.raises(ValueError):
        IsoscelesTriangle(5, 180)


def test_invalid_type():
    with pytest.raises(TypeError):
        EquilateralTriangle("abc")


def test_reader(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda message: "5.5")

    assert Reader.read_number("Введите число: ") == 5.5


def test_print_triangle(capsys):
    triangle = RightTriangle(3, 4)

    print_triangle(triangle)

    result = capsys.readouterr().out

    assert "Прямоугольный треугольник" in result
    assert "Площадь: 6.00" in result
    assert "Периметр: 12.00" in result
