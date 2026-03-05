"""Inventario de cartas usando Árbol Binario de Búsqueda"""

from src.node import Node


class CardInventoryBST:
    """Árbol Binario de Búsqueda para gestionar el inventario de cartas Yu-Gi-Oh!"""

    def __init__(self):
        self.root = None

    def insert(self, card):
        """Inserta una carta en el árbol"""
        if self.root is None:
            self.root = Node(card)
        else:
            self._insert(self.root, card)

    def _insert(self, current, card):
        """Método auxiliar para insertar recursivamente"""
        if card.serial < current.card.serial:
            if current.left is None:
                current.left = Node(card)
            else:
                self._insert(current.left, card)
        elif card.serial > current.card.serial:
            if current.right is None:
                current.right = Node(card)
            else:
                self._insert(current.right, card)
        else:
            print(f"El serial {card.serial} ya existe.")

    def search(self, serial):
        """Busca una carta por su serial"""
        return self._search(self.root, serial)

    def _search(self, current, serial):
        """Método auxiliar para buscar recursivamente"""
        if current is None:
            return None

        if serial == current.card.serial:
            return current.card
        elif serial < current.card.serial:
            return self._search(current.left, serial)
        else:
            return self._search(current.right, serial)

    def inorder(self):
        """Recorre el árbol en orden (inorden)"""
        self._inorder(self.root)

    def _inorder(self, current):
        """Método auxiliar para recorrido inorden"""
        if current:
            self._inorder(current.left)
            print(current.card)
            self._inorder(current.right)

    def get_all_cards(self):
        """Retorna todas las cartas en orden"""
        cards = []
        self._get_all_cards(self.root, cards)
        return cards

    def _get_all_cards(self, current, cards):
        """Método auxiliar para obtener todas las cartas"""
        if current:
            self._get_all_cards(current.left, cards)
            cards.append(current.card)
            self._get_all_cards(current.right, cards)

    def delete(self, serial):
        """Elimina una carta por su serial"""
        self.root = self._delete(self.root, serial)

    def _delete(self, current, serial):
        """Método auxiliar para eliminar recursivamente"""
        if current is None:
            return None

        if serial < current.card.serial:
            current.left = self._delete(current.left, serial)
        elif serial > current.card.serial:
            current.right = self._delete(current.right, serial)
        else:
            # Nodo encontrado - caso 1: sin hijos
            if current.left is None and current.right is None:
                return None
            # Caso 2: un hijo
            if current.left is None:
                return current.right
            if current.right is None:
                return current.left
            # Caso 3: dos hijos
            min_larger_node = self._find_min(current.right)
            current.card = min_larger_node.card
            current.right = self._delete(current.right, min_larger_node.card.serial)

        return current

    def _find_min(self, node):
        """Encuentra el nodo mínimo en un subtree"""
        current = node
        while current.left is not None:
            current = current.left
        return current
