from meu_projeto.frete.aereo import FreteAereo
from meu_projeto.frete.maritimo import FreteMaritimo
from meu_projeto.frete.rodoviario import FreteRodoviario
from meu_projeto.frete.estrategia_base import  EstrategiaFrete

class FabricaFrete:

    @staticmethod
    def criar(peso: float, distancia_km: float, urgente: bool = False) -> EstrategiaFrete:
        if urgente:
            return FreteAereo()

        if peso >= 500:
            # cargas muito pesadas: marítimo
            return FreteMaritimo()

        if distancia_km <= 300:
            return FreteRodoviario()

        # default: rodoviário para médias distâncias, aéreo para muito longas seria uma regra alternativa
        if distancia_km > 2000 and peso < 50:
            # para distâncias inter-regionais muito grandes e pacotes leves, vale o aéreo
            return FreteAereo()

        return FreteRodoviario()