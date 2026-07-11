"""
Módulo que contiene la clase Restaurante.

Esta clase administra los productos y clientes registrados
dentro del sistema Restaurante.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Administra los productos y clientes del sistema.
    """

    def __init__(self):
        """
        Inicializa las colecciones del sistema.
        """

        self.productos = []
        self.clientes = []

    # ==================================================
    # Métodos para gestionar productos
    # ==================================================

    def registrar_producto(self, producto: Producto):
        """
        Registra un producto en el restaurante.
        """

        self.productos.append(producto)

    def listar_productos(self):
        """
        Devuelve la lista de productos registrados.
        """

        return self.productos

    def buscar_producto(self, nombre: str):
        """
        Busca un producto por su nombre.
        """

        for producto in self.productos:

            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    # ==================================================
    # Métodos para gestionar clientes
    # ==================================================

    def registrar_cliente(self, cliente: Cliente):
        """
        Registra un cliente en el restaurante.
        """

        self.clientes.append(cliente)

    def listar_clientes(self):
        """
        Devuelve la lista de clientes registrados.
        """

        return self.clientes

    def buscar_cliente(self, nombre: str):
        """
        Busca un cliente por su nombre.
        """

        for cliente in self.clientes:

            if cliente.nombre.lower() == nombre.lower():
                return cliente

        return None