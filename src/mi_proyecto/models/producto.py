from datetime import datetime
from enum import Enum

class Categoria(Enum):
    """Categorías de productos de ferretería."""
    HERRAMIENTAS = "Herramientas"
    MATERIALES = "Materiales de Construcción"
    PINTURA = "Pintura y Accesorios"
    ELECTRICIDAD = "Electricidad"
    PLOMERIA = "Plomería"
    OTROS = "Otros"


class Producto:
    """Representa un producto en la ferretería."""
    _contador = 1000

    def __init__(self, nombre: str, descripcion: str, precio: float,
                 cantidad: int, categoria: Categoria):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        