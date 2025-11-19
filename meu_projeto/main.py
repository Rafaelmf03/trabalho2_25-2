from __future__ import annotations
import argparse
from meu_projeto.BD.conexao_mysql import inicializar_schema
from meu_projeto.BD.repositorio_envios import RepositorioEnvios
from meu_projeto.modelos.envio import Envio
from meu_projeto.fabrica.fabrica_frete import FabricaFrete


# ArgumentParser = classe da biblioteca argparse

def cria_interpretador() -> argparse.ArgumentParser:
    interpretador = argparse.ArgumentParser(prog="projeto_logistica", description="Simula cálculo de frete", )

    interpretador.add_argument("--origem", required = True, help ="nome da capital de origem")
    interpretador.add_argument("--destino", required = True, help ="nome da capital de destino")
    interpretador.add_argument("--peso", type = float, required = True,help="peso da encomenda em kg")
    interpretador.add_argument("--urgente", action = "store_true", help="forçar envio(aéreo)")
    interpretador.add_argument("--salvar", action = "store_true", help="salvar envio no BD")
    interpretador.add_argument("--listar", action = "store_true", help="listar envio no BD")
    return interpretador

def main()-> None:
    inicializar_schema()
    interpreta = cria_interpretador()
    argumento = interpreta.parse_args()

    if argumento.listar:
        repo = RepositorioEnvios()
        envios = repo.listar_todos()
        for (e) in envios:
            print(e)
        return
    envio = Envio(origem=argumento.origem, destino=argumento.destino, peso=argumento.peso, urgente=argumento.urgente)

    estrategia = FabricaFrete.criar(envio.peso, envio.distancia_km, envio.urgente)
    envio.definir_estrategia(estrategia)

    print(f"método escolhido: {envio.estrategia.__class__.__name__}")
    print(f"distância em km: {envio.distancia_km}")
    print(f"custo estimado: {envio.custo():.2f}")
    print(f"tempo estimado (horas): {envio.tempo_entrega_horas():.2f}")

    if argumento.salvar:
        repo = RepositorioEnvios()
        repo.salvar(envio)
        print("envio salvo no BD")

if __name__ == "__main__":
    main()