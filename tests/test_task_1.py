#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.people.module import Man, Student


def test_man_constructor():
    man = Man("Иван", 25, "Мужской", 75)

    assert man.name == "Иван"
    assert man.age == 25
    assert man.gender == "Мужской"
    assert man.weight == 75


def test_change_man_data():
    man = Man("Иван", 25, "Мужской", 75)

    man.set_name("Александр")
    man.set_age(26)
    man.set_weight(80)

    assert man.name == "Александр"
    assert man.age == 26
    assert man.weight == 80


def test_student_inheritance():
    student = Student("Артём", 19, "Мужской", 70, 2)

    assert isinstance(student, Man)

    student.set_age(20)
    student.set_weight(72)

    assert student.age == 20
    assert student.weight == 72


def test_set_year():
    student = Student("Артём", 19, "Мужской", 70, 2)

    student.set_year(3)

    assert student.year == 3


def test_increase_year():
    student = Student("Артём", 19, "Мужской", 70, 2)

    student.increase_year()

    assert student.year == 3


def test_invalid_name():
    with pytest.raises(ValueError):
        Man("", 25, "Мужской", 75)


def test_invalid_age():
    with pytest.raises(ValueError):
        Man("Иван", -1, "Мужской", 75)


def test_invalid_weight():
    with pytest.raises(ValueError):
        Man("Иван", 25, "Мужской", 0)


def test_invalid_year():
    with pytest.raises(ValueError):
        Student("Артём", 19, "Мужской", 70, 0)


def test_invalid_age_type():
    with pytest.raises(TypeError):
        Man("Иван", "25", "Мужской", 75)


def test_string_representation():
    student = Student("Артём", 19, "Мужской", 70, 2)

    assert "Артём" in str(student)
    assert "год обучения: 2" in str(student)
