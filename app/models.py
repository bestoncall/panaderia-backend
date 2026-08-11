from pydantic import BaseModel
from typing import Optional


class ProductoCrear(BaseModel):
    """
    Datos que se reciben al CREAR un producto.
    No incluye 'id' porque SQLite lo genera automáticamente.
    """
    nombre: str
    descripcion: Optional[str] = None
    categoria: Optional[str] = None
    precio: float
    stock: int
    imagen: Optional[str] = None


class Producto(ProductoCrear):
    """
    Representa un producto completo, tal como se DEVUELVE desde la base
    de datos. Hereda todos los campos de ProductoCrear y le agrega 'id'.
    """
    id: int


class ClienteCrear(BaseModel):
    """
    Datos que se reciben al CREAR un cliente.
    No incluye 'id_cliente' porque SQLite lo genera automáticamente.
    """
    nombres: str
    apellidos: str
    email: str
    telefono: Optional[str] = None
    foto_perfil: Optional[str] = None
    cliente_activo: bool = True


class Cliente(ClienteCrear):
    """
    Representa un cliente completo, tal como se DEVUELVE desde la base
    de datos. Hereda todos los campos de ClienteCrear y le agrega 'id_cliente'.
    """
    id_cliente: int