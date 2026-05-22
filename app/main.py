from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.responses import JSONResponse
from fastapi import Request

from app.database import (
    iniciar_base_datos,
    get_connection
)

app = FastAPI(title="When and Where to Exchange")


iniciar_base_datos()


@app.get("/", response_class=HTMLResponse)
def inicio():

    with open("templates/index.html", "r", encoding="utf-8") as archivo:

        contenido = archivo.read()

    return contenido


@app.post("/crear-cuenta")
async def crear_cuenta(request: Request):

    datos = await request.json()

    usuario = datos["usuario"]
    password = datos["password"]

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ?",
        (usuario,)
    )

    existe = cursor.fetchone()

    if existe:

        conexion.close()

        return JSONResponse(
            status_code=400,
            content={
                "mensaje": "El usuario ya existe"
            }
        )

    cursor.execute(
        """
        INSERT INTO usuarios
        (usuario, password)
        VALUES (?, ?)
        """,
        (usuario, password)
    )

    conexion.commit()

    conexion.close()

    return {
        "mensaje": "Cuenta creada correctamente"
    }


@app.post("/login")
async def login(request: Request):

    datos = await request.json()

    usuario = datos["usuario"]
    password = datos["password"]

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT * FROM usuarios
        WHERE usuario = ?
        AND password = ?
        """,
        (usuario, password)
    )

    usuario_encontrado = cursor.fetchone()

    conexion.close()

    if not usuario_encontrado:

        return JSONResponse(
            status_code=401,
            content={
                "mensaje": "Usuario o contraseña incorrectos"
            }
        )

    return {
        "mensaje": "Inicio de sesión correcto"
    }


@app.post("/guardar-estampita")
async def guardar_estampita(request: Request):

    datos = await request.json()

    usuario = datos["usuario"]
    estampita_id = datos["estampita_id"]
    estado = datos["estado"]

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        """
        INSERT OR REPLACE INTO progreso
        (usuario, estampita_id, estado)
        VALUES (?, ?, ?)
        """,
        (usuario, estampita_id, estado)
    )

    conexion.commit()

    conexion.close()

    return {
        "mensaje": "Estampita guardada"
    }


@app.get("/obtener-estampitas/{usuario}")
def obtener_estampitas(usuario: str):

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT estampita_id, estado
        FROM progreso
        WHERE usuario = ?
        """,
        (usuario,)
    )

    resultados = cursor.fetchall()

    conexion.close()

    datos = []

    for fila in resultados:

        datos.append({
            "estampita_id": fila["estampita_id"],
            "estado": fila["estado"]
        })

    return datos


@app.post("/crear-evento")
async def crear_evento(request: Request):

    datos = await request.json()

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        """
        INSERT INTO eventos
        (
            usuario,
            titulo,
            latitud,
            longitud,
            fecha,
            hora
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            datos["usuario"],
            datos["titulo"],
            datos["latitud"],
            datos["longitud"],
            datos["fecha"],
            datos["hora"]
        )
    )

    conexion.commit()

    conexion.close()

    return {
        "mensaje": "Evento creado"
    }


@app.get("/eventos")
def obtener_eventos():

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT *
        FROM eventos
        ORDER BY fecha, hora
        """
    )

    resultados = cursor.fetchall()

    conexion.close()

    eventos = []

    for fila in resultados:

        eventos.append({
            "usuario": fila["usuario"],
            "titulo": fila["titulo"],
            "latitud": fila["latitud"],
            "longitud": fila["longitud"],
            "fecha": fila["fecha"],
            "hora": fila["hora"]
        })

    return eventos