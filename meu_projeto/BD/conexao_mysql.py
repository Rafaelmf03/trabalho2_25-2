
import mysql.connector
from mysql.connector import MySQLConnection
import os

def obter_conexao() -> MySQLConnection:
    host = os.getenv("MYSQL_HOST", "localhost")
    port = int(os.getenv("MYSQL_PORT", "3306"))
    user = os.getenv("MYSQL_USER", "rafa")
    password = os.getenv("MYSQL_PASSWORD", "070404")
    database = os.getenv("MYSQL_DATABASE", "logistica")

    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        autocommit=True
    )
    return conn

def inicializar_schema() -> None:
    conn = obter_conexao()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS envios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        origem VARCHAR(100),
        destino VARCHAR(100),
        peso DOUBLE,
        urgente TINYINT,
        distancia_km DOUBLE,
        estrategia VARCHAR(100),
        custo DOUBLE,
        tempo_horas DOUBLE,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cursor.close()
    conn.close()