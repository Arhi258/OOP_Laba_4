#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from itertools import count


class Character:
    _ids = count(1)

    def __init__(self, team):
        self.id = next(Character._ids)
        self.team = team


class Hero(Character):
    def __init__(self, team):
        super().__init__(team)
        self.level = 1

    def level_up(self):
        self.level += 1


class Soldier(Character):
    def __init__(self, team):
        super().__init__(team)
        self.hero = None

    def follow(self, hero):
        if not isinstance(hero, Hero):
            raise TypeError("Солдат может следовать только за героем.")

        self.hero = hero
