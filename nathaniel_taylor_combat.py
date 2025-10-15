"""
Name: Nathaniel Taylor
Project: Turn-based combat game
Date: Tuesday, October 14, 2025
Description: A combat game that allows the user to create a class and fight in turn-based format.
"""

import nathaniel_taylor_tbc as tbc

hero = tbc.Character()
hero.name = "Fox"
hero.hitPoints = 10
hero.hitChance = 50
hero.maxDamage = 5
hero.armor = 2

monster = tbc.Character("Grungus", 20, 30, 5, 0)

hero.printStats()
monster.printStats()

tbc.fight(hero, monster)
