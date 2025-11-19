from .estrategia_base import EstrategiaFrete

class FreteRodoviario(EstrategiaFrete):

    def calcular_custo(self, peso: float, distancia_km: float) -> float:
        return 10.0 + (0.2 * peso) + (0.3 * distancia_km)

    def estimar_tempo_horas(self, distancia_km: float) -> float:
        velocidade = 70
        return distancia_km / velocidade