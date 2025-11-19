from .estrategia_base import EstrategiaFrete

class FreteAereo(EstrategiaFrete):

    def calcular_custo(self, peso: float, distancia_km: float) -> float:
        return 10.0 + (0.08 * peso) + (0.1 * distancia_km)


    def estimar_tempo_horas(self, distancia_km: float) -> float:
        velocidade = 550
        return distancia_km / velocidade
