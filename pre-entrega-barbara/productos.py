# ==========================================
# Sistema de Gestión Básica de Productos
# ==========================================

# Lista principal donde se almacenarán los productos
# Cada producto será una sub-lista:
# [nombre, categoría, precio]

productos = []


# ==========================================
# Función: Agregar producto
# ==========================================
def agregar_producto():

    print("\n--- AGREGAR PRODUCTO ---")

    # Validación del nombre
    while True:
        nombre = input("Ingrese el nombre del producto: ").strip()

        if nombre == "":
            print("ERROR: El nombre no puede estar vacío.")
        else:
            break

    # Validación de la categoría
    while True:
        categoria = input("Ingrese la categoría del producto: ").strip()

        if categoria == "":
            print("ERROR: La categoría no puede estar vacía.")
        else:
            break

    # Validación del precio
    while True:
        precio = input("Ingrese el precio del producto (sin centavos): ").strip()

        # Verifica que el dato ingresado sea numérico
        if not precio.isdigit():
            print("ERROR: Debe ingresar un número entero positivo.")
        else:
            precio = int(precio)
            break

    # Crear sublista del producto
    producto = [nombre, categoria, precio]

    # Agregar producto a la lista principal
    productos.append(producto)

    print("Producto agregado correctamente.")


# ==========================================
# Función: Mostrar productos
# ==========================================
def mostrar_productos():

    print("\n--- LISTA DE PRODUCTOS ---")

    # Verificar si la lista está vacía
    if len(productos) == 0:
        print("No hay productos registrados.")
    else:

        # Recorrer la lista con FOR
        for i in range(len(productos)):

            print(f"\nProducto N° {i + 1}")
            print(f"Nombre: {productos[i][0]}")
            print(f"Categoría: {productos[i][1]}")
            print(f"Precio: ${productos[i][2]}")


# ==========================================
# Función: Buscar producto
# ==========================================
def buscar_producto():

    print("\n--- BUSCAR PRODUCTO ---")

    nombre_busqueda = input("Ingrese el nombre del producto a buscar: ").strip()

    # Validación
    if nombre_busqueda == "":
        print("ERROR: Debe ingresar un nombre.")
        return

    encontrado = False

    # Buscar coincidencias
    for i in range(len(productos)):

        nombre_producto = productos[i][0]

        # Comparación sin importar mayúsculas/minúsculas
        if nombre_busqueda.lower() in nombre_producto.lower():

            print(f"\nProducto encontrado N° {i + 1}")
            print(f"Nombre: {productos[i][0]}")
            print(f"Categoría: {productos[i][1]}")
            print(f"Precio: ${productos[i][2]}")

            encontrado = True

    # Si no encontró coincidencias
    if not encontrado:
        print("No se encontraron productos con ese nombre.")


# ==========================================
# Función: Eliminar producto
# ==========================================
def eliminar_producto():

    print("\n--- ELIMINAR PRODUCTO ---")

    # Verificar si existen productos
    if len(productos) == 0:
        print("No hay productos para eliminar.")
        return

    # Mostrar productos antes de eliminar
    mostrar_productos()

    while True:

        posicion = input(
            "\nIngrese el número del producto a eliminar: "
        ).strip()

        # Validar número entero
        if not posicion.isdigit():
            print("ERROR: Debe ingresar un número válido.")
            continue

        posicion = int(posicion)

        # Validar rango correcto
        if posicion < 1 or posicion > len(productos):
            print("ERROR: Número fuera de rango.")
        else:
            break

    # Eliminar producto
    producto_eliminado = productos.pop(posicion - 1)

    print(
        f"Producto '{producto_eliminado[0]}' eliminado correctamente."
    )


# ==========================================
# Programa principal
# ==========================================

while True:

    print("\n====================================")
    print(" Menú - Sistema de Gestión Básica")
    print("====================================")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")

    opcion = input("\nSeleccione una opción: ").strip()

    # ======================================
    # Validación de opciones del menú
    # ======================================

    if opcion == "1":
        agregar_producto()

    elif opcion == "2":
        mostrar_productos()

    elif opcion == "3":
        buscar_producto()

    elif opcion == "4":
        eliminar_producto()

    elif opcion == "5":
        print("\nSaliendo del sistema...")
        print("Programa finalizado.")
        break

    else:
        print("ERROR: Opción inválida.")
