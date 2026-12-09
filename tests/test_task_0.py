#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_0.characters.module import Character, Hero, Soldier


def test_inheritance():
    assert isinstance(Hero("Красные"), Character)
    assert isinstance(Soldier("Синие"), Character)


def test_unique_ids():
    characters = [Hero("А"), Soldier("А"), Hero("Б"), Soldier("Б")]

    assert len({character.id for character in characters}) == 4


def test_team():
    hero = Hero("Красные")

    assert hero.team == "Красные"


def test_level_up():
    hero = Hero("Красные")

    assert hero.level == 1

    hero.level_up()
    hero.level_up()

    assert hero.level == 3


def test_follow():
    hero = Hero("Красные")
    soldier = Soldier("Красные")

    assert soldier.hero is None

    soldier.follow(hero)

    assert soldier.hero is hero


def test_invalid_hero():
    soldier = Soldier("Красные")

    with pytest.raises(TypeError):
        soldier.follow(Soldier("Красные"))
