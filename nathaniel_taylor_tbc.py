"""
Name: Nathaniel Taylor
Project: Turn-based combat game
Date: Tuesday, October 14, 2025
Description: A combat game that allows the user to create a class and fight in turn-based format.
"""

import random

class Character:
    def __init__(self, name="Unnamed", hitPoints=0, hitChance=50, maxDamage=1, armor=0):
        self.name = name
        self.hitPoints = hitPoints
        self.hitChance = hitChance
        self.maxDamage = maxDamage
        self.armor = armor

    def testInt(self, value, min=0, max=100, default=0):
        out = default
        if isinstance(value, int):
            if min <= value <= max:
                out = value
        return out

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if isinstance(value, str):
            self._name = value
        else:
            self._name = "Unnamed"

    @property
    def hitPoints(self):
        return self._hitPoints
    @hitPoints.setter
    def hitPoints(self, value):
        if isinstance(value, int):
            self._hitPoints = value
        else:
            self._hitPoints = 0

    @property
    def hitChance(self):
        return self._hitChance
    @hitChance.setter
    def hitChance(self, value):
        self._hitChance = self.testInt(value, 0, 100, 50)

    @property
    def maxDamage(self):
        return self._maxDamage
    @maxDamage.setter
    def maxDamage(self, value):
        self._maxDamage = max(1, value) if isinstance(value, int) else 1

    @property
    def armor(self):
        return self._armor
    @armor.setter
    def armor(self, value):
        self._armor = max(0, value) if isinstance(value, int) else 0

    def printStats(self):
        print(f"{self.name}")
        print("==================")
        print(f"Hit points: {self.hitPoints}")
        print(f"Hit chance: {self.hitChance}")
        print(f"Max damage: {self.maxDamage}")
        print(f"Armor:      {self.armor}\n")

    def hit(self, target):
        roll = random.randint(1, 100)
        if roll <= self.hitChance:
            damage = random.randint(1, self.maxDamage)
            effective_damage = max(0, damage - target.armor)
            target.hitPoints -= effective_damage
            print(f"{self.name} hits {target.name}...")
            print(f"  for {damage} points of damage")
            print(f"  {target.name}'s armor can absorb {target.armor} points")
            return True
        else:
            print(f"{self.name} misses {target.name}!")
            return False

def fight(c1, c2):
    while c1.hitPoints > 0 and c2.hitPoints > 0:
        c1.hit(c2)
        if c2.hitPoints <= 0:
            print(f"{c1.name} wins!")
            break
        c2.hit(c1)
        if c1.hitPoints <= 0:
            print(f"{c2.name} wins!")
            break
        print(f"{c1.name}: {c1.hitPoints} HP")
        print(f"{c2.name}: {c2.hitPoints} HP\n")
