from fastapi import APIRouter, HTTPException
from app.models import Cliente, ClienteCrear
from app.database import obtener_conexion

router = APIRouter()


@router.get("/clientes", response_model=list[Cliente])
def obtener_todos_los_clientes():
    # 1. Abrimos la conexión a SQLite
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # 2. Ejecutamos el comando SQL para traer todo
    cursor.execute("SELECT * FROM clientes")
    clientes_db = cursor.fetchall()

    # 3. Cerramos la conexión
    conexion.close()

    # 4. Convertimos los datos para que FastAPI los vuelva JSON
    return [dict(row) for row in clientes_db]


@router.post("/clientes", response_model=Cliente)
def crear_nuevo_cliente(cliente: ClienteCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # 1. Insertamos los datos. Los signos '?' son por seguridad (evitan hackeos por inyección SQL)
    cursor.execute('''
        INSERT INTO clientes (nombres, apellidos, email, telefono, foto_perfil, cliente_activo)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (cliente.nombres, cliente.apellidos, cliente.email, cliente.telefono, cliente.foto_perfil, cliente.cliente_activo))

    conexion.commit()

    # 2. Le preguntamos a SQLite qué 'id_cliente' le acaba de asignar
    nuevo_id = cursor.lastrowid
    conexion.close()

    # 3. Armamos el cliente completo (los datos que mandó el frontend + el nuevo ID)
    cliente_creado = {**cliente.dict(), "id_cliente": nuevo_id}

    return cliente_creado


@router.get("/clientes/{id_cliente}", response_model=Cliente)
def obtener_un_cliente(id_cliente: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # Buscamos específicamente donde el id_cliente coincida
    cursor.execute("SELECT * FROM clientes WHERE id_cliente = ?", (id_cliente,))
    cliente_db = cursor.fetchone()  # fetchone() trae solo un resultado
    conexion.close()

    # Si el cliente no existe, le devolvemos un error 404 al frontend
    if cliente_db is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    return dict(cliente_db)


@router.put("/clientes/{id_cliente}", response_model=Cliente)
def actualizar_cliente(id_cliente: int, cliente: ClienteCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute('''
        UPDATE clientes
        SET nombres = ?, apellidos = ?, email = ?, telefono = ?, foto_perfil = ?, cliente_activo = ?
        WHERE id_cliente = ?
    ''', (cliente.nombres, cliente.apellidos, cliente.email, cliente.telefono, cliente.foto_perfil, cliente.cliente_activo, id_cliente))

    # rowcount nos dice cuántas filas se modificaron. Si es 0, el ID no existía.
    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    conexion.commit()
    conexion.close()

    # Devolvemos los datos actualizados con su ID
    return {**cliente.dict(), "id_cliente": id_cliente}


@router.delete("/clientes/{id_cliente}")
def eliminar_cliente(id_cliente: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM clientes WHERE id_cliente = ?", (id_cliente,))

    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    conexion.commit()
    conexion.close()

    return {"mensaje": "Cliente eliminado exitosamente"}
