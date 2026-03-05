"""Programa principal para gestionar el inventario de cartas Yu-Gi-Oh!"""

from src.models import Card
from src.inventory import CardInventoryBST


def main():
    """Funcion principal del programa"""
    inventory = CardInventoryBST()

    # Crear cartas Yu-Gi-Oh!
    card1 = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)
    card2 = Card("A05", "Dark Magician", "Monstruo", 2500, 2100)
    card3 = Card("A03", "Red-Eyes Black Dragon", "Monstruo", 2400, 2000)
    card4 = Card("B02", "Monster Reborn", "Magica")
    card5 = Card("A02", "Summoned Skull", "Monstruo", 2500, 1200)

    # Insertar en el arbol
    print("=== Insertando cartas en el inventario ===")
    inventory.insert(card1)
    inventory.insert(card2)
    inventory.insert(card3)
    inventory.insert(card4)
    inventory.insert(card5)

    print("\n=== Inventario Ordenado (Inorden) ===")
    inventory.inorder()

    print("\n=== Buscar carta A03 ===")
    result = inventory.search("A03")
    if result:
        print(result)
    else:
        print("Carta no encontrada.")

    # Ejemplo de busqueda de carta inexistente
    print("\n=== Buscar carta Z99 ===")
    result = inventory.search("Z99")
    if result:
        print(result)
    else:
        print("Carta no encontrada.")

    # Ejemplo de eliminacion
    print("\n=== Eliminando carta A02 ===")
    inventory.delete("A02")

    print("\n=== Inventario despues de eliminar ===")
    inventory.inorder()


if __name__ == "__main__":
    main()
