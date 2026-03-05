# Yu-Gi-Oh! Card Inventory

Sistema de gestion de inventario de cartas Yu-Gi-Oh! utilizando un Arbol Binario de Busqueda (BST).

## Estructura del Proyecto

```
yugi_Bin/
├── main.py                 # Programa principal
├── src/
│   ├── models.py          # Clase Card - Modelo de carta
│   ├── node.py           # Clase Node - Nodo del arbol BST
│   └── inventory.py      # Clase CardInventoryBST - Arbol Binario de Busqueda
└── tests/
    └── test_inventory.py # Pruebas unitarias
```

## Caracteristicas

- **Modelo de Carta**: Representa cartas Yu-Gi-Oh! con serial, nombre, tipo, ataque y defensa
- **Arbol Binario de Busqueda**: Estructura de datos para gestionar el inventario
- **Operaciones**:
  - Insertar cartas
  - Buscar por serial
  - Recorrido inorden (ordenado)
  - Eliminar cartas
  - Obtener todas las cartas

## Uso

### Ejecutar el programa principal

```bash
python main.py
```

### Ejecutar las pruebas

```bash
python tests/test_inventory.py
```

## Ejemplo de Uso

```python
from src.models import Card
from src.inventory import CardInventoryBST

# Crear inventario
inventory = CardInventoryBST()

# Crear cartas
card1 = Card("A01", "Blue-Eyes White Dragon", "Monstruo", 3000, 2500)
card2 = Card("A05", "Dark Magician", "Monstruo", 2500, 2100)

# Insertar
inventory.insert(card1)
inventory.insert(card2)

# Buscar
result = inventory.search("A01")
print(result)  # A01 - Blue-Eyes White Dragon (Monstruo) ATK:3000 DEF:2500

# Listar ordenado
inventory.inorder()
```

## Pruebas

El proyecto incluye 7 pruebas unitarias:
- test_insert_and_search
- test_insert_multiple_cards
- test_search_nonexistent
- test_duplicate_serial
- test_inorder_traversal
- test_delete_leaf_node
- test_get_all_cards
