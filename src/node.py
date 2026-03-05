"""Nodo para el Árbol Binario de Búsqueda"""


class Node:
    """Representa un nodo en el árbol binario de búsqueda"""

    def __init__(self, card):
        self.card = card
        self.left = None
        self.right = None

    def __repr__(self):
        return f"Node(card={self.card.serial})"
