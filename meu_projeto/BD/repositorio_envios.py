from typing import List
from meu_projeto.modelos.envio import Envio
from meu_projeto.BD.conexao_mysql import obter_conexao, inicializar_schema

class RepositorioEnvios:

    def __init__(self) -> None:
        inicializar_schema()

    def salvar(self, envio: Envio) -> None:
        conn = obter_conexao()
        cursor = conn.cursor()
        sql = """
        INSERT INTO envios (origem, destino, peso, urgente, distancia_km, estrategia, custo, tempo_horas)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        dados = (
            envio.origem,
            envio.destino,
            envio.peso,
            int(envio.urgente),
            envio.distancia_km,
            envio.estrategia.__class__.__name__,
            envio.custo(),
            envio.tempo_entrega_horas()
        )
        cursor.execute(sql, dados)
        cursor.close()
        conn.close()

    def listar_todos(self) -> List[dict]:
        conn = obter_conexao()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM envios ORDER BY criado_em DESC")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
