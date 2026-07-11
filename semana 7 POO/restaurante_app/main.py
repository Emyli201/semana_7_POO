"""
Programa principal del Sistema de Restaurante.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# ==========================================
# Funciones para productos
# ==========================================

def registrar_producto(restaurante):
    """Registra un nuevo producto."""

    print("\n--- Registrar Producto ---")

    nombre = input("Nombre del producto: ")
    categoria = input("Categoría: ")
    precio = float(input("Precio: "))

    disponible = input("¿Está disponible? (si/no): ").lower() == "si"

    try:
        producto = Producto(nombre, categoria, precio, disponible)
        restaurante.registrar_producto(producto)
        print("\nProducto registrado correctamente.")

    except ValueError as e:
        print(f"\nError: {e}")


def listar_productos(restaurante):
    """Muestra todos los productos."""

    print("\n--- Lista de Productos ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto.mostrar_informacion())


def buscar_producto(restaurante):
    """Busca un producto por su nombre."""

    print("\n--- Buscar Producto ---")

    nombre = input("Ingrese el nombre del producto: ")

    producto = restaurante.buscar_producto(nombre)

    if producto:
        print(producto.mostrar_informacion())
    else:
        print("Producto no encontrado.")


# ==========================================
# Funciones para clientes
# ==========================================

def registrar_cliente(restaurante):
    """Registra un nuevo cliente."""

    print("\n--- Registrar Cliente ---")

    nombre = input("Nombre: ")
    correo = input("Correo electrónico: ")
    id_cliente = input("ID del cliente: ")

    cliente = Cliente(nombre, correo, id_cliente)

    restaurante.registrar_cliente(cliente)

    print("\nCliente registrado correctamente.")


def listar_clientes(restaurante):
    """Muestra todos los clientes."""

    print("\n--- Lista de Clientes ---")

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No existen clientes registrados.")
        return

    for cliente in clientes:
        print(cliente.mostrar_informacion())


def buscar_cliente(restaurante):
    """Busca un cliente por su nombre."""

    print("\n--- Buscar Cliente ---")

    nombre = input("Ingrese el nombre del cliente: ")

    cliente = restaurante.buscar_cliente(nombre)

    if cliente:
        print(cliente.mostrar_informacion())
    else:
        print("Cliente no encontrado.")


# ==========================================
# Menú principal
# ==========================================

def mostrar_menu():
    """Muestra el menú principal."""

    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def main():
    """Ejecuta el sistema."""

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            listar_productos(restaurante)

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            registrar_cliente(restaurante)

        elif opcion == "5":
            listar_clientes(restaurante)

        elif opcion == "6":
            buscar_cliente(restaurante)

        elif opcion == "7":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida.")


if __name__ == "__main__":
    main()