"""Modelo de carta Yu-Gi-Oh!"""


class Card:
    """Representa una carta del juego Yu-Gi-Oh!"""

    def __init__(self, serial, name, card_type, attack=0, defense=0):
        self.serial = serial
        self.name = name
        self.card_type = card_type
        self.attack = attack
        self.defense = defense

    def __str__(self):
        return f"{self.serial} - {self.name} ({self.card_type}) ATK:{self.attack} DEF:{self.defense}"

    def __repr__(self):
        return f"Card(serial='{self.serial}', name='{self.name}', card_type='{self.card_type}', attack={self.attack}, defense={self.defense})"
