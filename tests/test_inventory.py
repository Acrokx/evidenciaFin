"""Pruebas unitarias para el inventario de cartas"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import Card
from src.inventory import CardInventoryBST


def test_insert_and_search():
    """Prueba插入 y búsqueda de una carta"""
    inventory = CardInventoryBST()
    card = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)

    inventory.insert(card)
    result = inventory.search("A01")

    assert result is not None, "La carta deberia existir en el inventario"
    assert result.name == "Blue-Eyes White Dragon", "El nombre deberia ser Blue-Eyes White Dragon"
    assert result.serial == "A01", "El serial deberia ser A01"
    print("PASSED: test_insert_and_search")


def test_insert_multiple_cards():
    """Prueba la inserción de múltiples cartas"""
    inventory = CardInventoryBST()

    card1 = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)
    card2 = Card("A05", "Dark Magician", "Monstruo", 2500, 2100)
    card3 = Card("A03", "Red-Eyes Black Dragon", "Monstruo", 2400, 2000)

    inventory.insert(card1)
    inventory.insert(card2)
    inventory.insert(card3)

    assert inventory.search("A01") is not None
    assert inventory.search("A05") is not None
    assert inventory.search("A03") is not None
    print("PASSED: test_insert_multiple_cards")


def test_search_nonexistent():
    """Prueba la búsqueda de una carta que no existe"""
    inventory = CardInventoryBST()
    card = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)

    inventory.insert(card)
    result = inventory.search("Z99")

    assert result is None, "La carta no deberia existir"
    print("PASSED: test_search_nonexistent")


def test_duplicate_serial():
    """Prueba que no se permiten duplicados"""
    inventory = CardInventoryBST()

    card1 = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)
    card2 = Card("A01", "Dark Magician", "Monstruo", 2500, 2100)

    inventory.insert(card1)
    inventory.insert(card2)  # No debería insertar

    # Solo deberia haber una carta
    result = inventory.search("A01")
    assert result.name == "Blue-Eyes White Dragon", "Deberia mantener la primera carta"
    print("PASSED: test_duplicate_serial")


def test_inorder_traversal():
    """Prueba el recorrido inorden del árbol"""
    inventory = CardInventoryBST()

    cards = [
        Card("A05", "Dark Magician", "Monstruo", 2500, 2100),
        Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500),
        Card("A03", "Red-Eyes Black Dragon", "Monstruo", 2400, 2000),
    ]

    for card in cards:
        inventory.insert(card)

    all_cards = inventory.get_all_cards()
    serials = [c.serial for c in all_cards]

    # Verificar que estan ordenados
    assert serials == ["A01", "A03", "A05"], "Las cartas deberian estar ordenadas por serial"
    print("PASSED: test_inorder_traversal")


def test_delete_leaf_node():
    """Prueba la eliminación de un nodo hoja"""
    inventory = CardInventoryBST()

    card1 = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)
    card2 = Card("A05", "Dark Magician", "Monstruo", 2500, 2100)

    inventory.insert(card1)
    inventory.insert(card2)

    # Eliminar el nodo hoja
    inventory.delete("A05")

    assert inventory.search("A05") is None, "La carta deberia haber sido eliminada"
    assert inventory.search("A01") is not None, "La otra carta deberia seguir existiendo"
    print("PASSED: test_delete_leaf_node")


def test_get_all_cards():
    """Prueba obtener todas las cartas"""
    inventory = CardInventoryBST()

    cards = [
        Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500),
        Card("A02", "Dark Magician", "Monstruo", 2500, 2100),
        Card("A03", "Red-Eyes Black Dragon", "Monstruo", 2400, 2000),
    ]

    for card in cards:
        inventory.insert(card)

    all_cards = inventory.get_all_cards()

    assert len(all_cards) == 3, "Deberian haber 3 cartas"
    print("PASSED: test_get_all_cards")


if __name__ == "__main__":
    print("=== Ejecutando pruebas ===\n")

    test_insert_and_search()
    test_insert_multiple_cards()
    test_search_nonexistent()
    test_duplicate_serial()
    test_inorder_traversal()
    test_delete_leaf_node()
    test_get_all_cards()

    print("\n=== Todas las pruebas pasaron! ===")
