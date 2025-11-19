from dataclasses import dataclass, field
from typing import Optional
from meu_projeto.frete.estrategia_base import EstrategiaFrete
from meu_projeto.modelos.distancia_capitais import distancia_entre_capitais_km

@dataclass
class Envio:
    origem: str
    destino: str
    peso: float
    urgente: bool = False
    estrategia: Optional[EstrategiaFrete] = field(default=None, repr=False)
    distancia_km: float = field(init=False)

    def __post_init__(self):
        # calcula distância entre capitais ao inicializar
        self.distancia_km = distancia_entre_capitais_km(self.origem, self.destino)

    def definir_estrategia(self, estrategia: EstrategiaFrete) -> None:
        self.estrategia = estrategia

    def custo(self) -> float:
        if not self.estrategia:
            raise RuntimeError("Estratégia não definida para o envio.")
        return self.estrategia.calcular_custo(self.peso, self.distancia_km)

    def tempo_entrega_horas(self) -> float:
        if not self.estrategia:
            raise RuntimeError("Estratégia não definida para o envio.")
        return self.estrategia.estimar_tempo_horas(self.distancia_km)

    def to_dict(self) -> dict:
        return {
            "origem": self.origem,
            "destino": self.destino,
            "peso": self.peso,
            "urgente": int(self.urgente),
            "distancia_km": self.distancia_km,
            "estrategia": self.estrategia.__class__.__name__ if self.estrategia else None,
            "custo": self.custo() if self.estrategia else None,
            "tempo_horas": self.tempo_entrega_horas() if self.estrategia else None,
        }

    def __str__(self) -> str:
        return (f"Envio(origem={self.origem}, destino={self.destino}, peso={self.peso}kg, "
                f"distancia={self.distancia_km:.1f}km, estrategia={self.estrategia.__class__.__name__ if self.estrategia else 'None'})")