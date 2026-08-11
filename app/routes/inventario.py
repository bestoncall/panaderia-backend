from fastapi import APIRouter, HTTPException
from app.models import Producto, ProductoCrear  # ¡Aquí ya usando models!
from app.database import obtener_conexion

router = APIRouter()


@router.get("/productos", response_model=list[Producto])
def obtener_todos_los_productos():
    # 1. Abrimos la conexión a SQLite
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    # 2. Ejecutamos el comando SQL para traer todo
    cursor.execute("SELECT * FROM productos")
    productos_db = cursor.fetchall()
    
    # 3. Cerramos la conexión
    conexion.close()
    
    # 4. Convertimos los datos para que FastAPI los vuelva JSON
    return [dict(row) for row in productos_db]


@router.post("/productos", response_model=Producto)
def crear_nuevo_producto(producto: ProductoCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    # 1. Insertamos los datos. Los signos '?' son por seguridad (evitan hackeos por inyección SQL)
    cursor.execute('''
        INSERT INTO productos (nombre, descripcion, categoria, precio, stock, imagen)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (producto.nombre, producto.descripcion, producto.categoria, producto.precio, producto.stock, producto.imagen))
    
    conexion.commit()
    
    # 2. Le preguntamos a SQLite qué 'id' le acaba de asignar a este pan
    nuevo_id = cursor.lastrowid 
    conexion.close()
    
    # 3. Armamos el producto completo (los datos que mandó el frontend + el nuevo ID)
    producto_creado = {**producto.dict(), "id": nuevo_id}
    
    return producto_creado


@router.get("/productos/{producto_id}", response_model=Producto)
def obtener_un_producto(producto_id: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    # Buscamos específicamente donde el id coincida
    cursor.execute("SELECT * FROM productos WHERE id = ?", (producto_id,))
    producto_db = cursor.fetchone() # fetchone() trae solo un resultado
    conexion.close()
    
    # Si el producto no existe, le devolvemos un error 404 al frontend
    if producto_db is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
        
    return dict(producto_db)


@router.put("/productos/{producto_id}", response_model=Producto)
def actualizar_producto(producto_id: int, producto: ProductoCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    cursor.execute('''
        UPDATE productos 
        SET nombre = ?, descripcion = ?, categoria = ?, precio = ?, stock = ?, imagen = ?
        WHERE id = ?
    ''', (producto.nombre, producto.descripcion, producto.categoria, producto.precio, producto.stock, producto.imagen, producto_id))
    
    # rowcount nos dice cuántas filas se modificaron. Si es 0, el ID no existía.
    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Producto no encontrado")
        
    conexion.commit()
    conexion.close()
    
    # Devolvemos los datos actualizados con su ID
    return {**producto.dict(), "id": producto_id}


@router.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    cursor.execute("DELETE FROM productos WHERE id = ?", (producto_id,))
    
    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Producto no encontrado")
        
    conexion.commit()
    conexion.close()
    
    return {"mensaje": "Producto eliminado exitosamente"}