"""
Módulo que contiene la clase Cliente.
"""

from dataclasses import dataclass


@dataclass
class Cliente:
    """
    Representa un cliente dentro del sistema Restaurante.
    """

    nombre: str
    correo: str
    id_cliente: str

    def mostrar_informacion(self) -> str:
        """
        Devuelve la información del cliente en formato legible.
        """

        return (
            f"ID: {self.id_cliente} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )