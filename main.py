def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "=" * 70)
    print("        SISTEMA DE GESTIÓN DE FERRETERÍA")
    print("=" * 70)
    print("1. Agregar nuevo producto")
    print("2. Ver todos los productos")
    print("3. Buscar producto por ID")
    print("4. Registrar venta (disminuir stock)")
    print("5. Agregar stock a producto")
    print("6. Ver productos por categoría")
    print("7. Generar reporte completo")
    print("8. Eliminar producto")
    print("0. Salir")
    print("=" * 70)


def agregar_producto_menu(inventario: Inventario):
    """Menú para agregar un producto."""
    print("\n--- AGREGAR NUEVO PRODUCTO ---")
    nombre = input("Nombre del producto: ")
    descripcion = input("Descripción: ")
    precio = float(input("Precio (S/.): "))
    cantidad = int(input("Cantidad inicial: "))
    
    print("\nCategorías disponibles:")
    for i, cat in enumerate(Categoria, 1):
        print(f"{i}. {cat.value}")
    
    opcion_cat = int(input("Seleccione categoría (número): "))
    categoria = list(Categoria)[opcion_cat - 1]
    
    try:
        producto = inventario.agregar_producto(nombre, descripcion, precio, cantidad, categoria)
        print(f"\n✓ Producto agregado exitosamente con ID: {producto.id_producto}")
    except ValueError as e:
        print(f"\n✗ Error: {e}")


def registrar_venta(inventario: Inventario):
    """Registra una venta (disminuye stock)."""
    print("\n--- REGISTRAR VENTA ---")
    id_producto = int(input("ID del producto: "))
    cantidad = int(input("Cantidad vendida: "))
    
    try:
        inventario.disminuir_stock(id_producto, cantidad)
        print(f"\n✓ Venta registrada exitosamente. Stock actualizado.")
    except ValueError as e:
        print(f"\n✗ Error: {e}")


def agregar_stock(inventario: Inventario):
    """Agrega stock a un producto."""
    print("\n--- AGREGAR STOCK ---")
    id_producto = int(input("ID del producto: "))
    cantidad = int(input("Cantidad a agregar: "))
    
    try:
        inventario.aumentar_stock(id_producto, cantidad)
        print(f"\n✓ Stock agregado exitosamente.")
    except ValueError as e:
        print(f"\n✗ Error: {e}")


def ver_por_categoria(inventario: Inventario):
    """Muestra productos por categoría."""
    print("\n--- PRODUCTOS POR CATEGORÍA ---")
    print("\nCategorías disponibles:")
    for i, cat in enumerate(Categoria, 1):
        print(f"{i}. {cat.value}")
    
    opcion_cat = int(input("\nSeleccione categoría (número): "))
    categoria = list(Categoria)[opcion_cat - 1]
    
    productos = inventario._repositorio.obtener_por_categoria(categoria)
    print(f"\n{categoria.value}:")
    print(Formateadores.formatear_lista_productos(productos))
