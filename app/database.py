import sqlite3
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")

if not os.path.exists(DATA_DIR):

    os.makedirs(DATA_DIR)


DB_NAME = os.path.join(DATA_DIR, "app.db")


def get_connection():

    conexion = sqlite3.connect(DB_NAME)

    conexion.row_factory = sqlite3.Row

    return conexion


def iniciar_base_datos():

    conexion = get_connection()

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progreso (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            estampita_id TEXT NOT NULL,
            estado TEXT NOT NULL,
            UNIQUE(usuario, estampita_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            titulo TEXT NOT NULL,
            latitud TEXT NOT NULL,
            longitud TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL
        )
    """)

    conexion.commit()

    conexion.close()