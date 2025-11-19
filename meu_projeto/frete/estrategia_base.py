from abc import ABC, abstractmethod

class EstrategiaFrete(ABC):

    @abstractmethod
    def calcular_custo(self, peso: float, distancia_km: float) -> float:
        pass

    @abstractmethod
    def estimar_tempo_horas(self, distancia_km: float) -> float:
        pass
