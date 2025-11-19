from math import radians, sin, cos, sqrt, asin
from typing import Tuple, Dict

_CAPITAIS: Dict[str, Tuple[float, float]] = {
    "rio de janeiro": (-22.9068, -43.1729),
    "Rio de Janeiro": (-22.9068, -43.1729),
    "RJ": (-22.9068, -43.1729),
    "são paulo": (-23.5505, -46.6333),
    "sao paulo": (-23.5505, -46.6333),
    "SP": (-23.5505, -46.6333),
    "brasília": (-15.793889, -47.882778),
    "brasilia": (-15.793889, -47.882778),
    "salvador": (-12.977749, -38.501629),
    "belém": (-1.455833, -48.503887),
    "belem": (-1.455833, -48.503887),
    "fortaleza": (-3.71722, -38.54306),
    "recife": (-8.04756, -34.877),
    "curitiba": (-25.4284, -49.2733),
    "porto alegre": (-30.0346, -51.2177),
    "manaus": (-3.119028, -60.021728),
    "joão pessoa": (-7.119495, -34.845011),
    "joao pessoa": (-7.119495, -34.845011),
    "maceió": (-9.66599, -35.735),
    "florianópolis": (-27.5949, -48.5477),
    "teresina": (-5.0932, -42.8034),
    "palmas": (-10.162, -48.3276),
    "aracaju": (-10.9472, -37.0731),
    "campo grande": (-20.4697, -54.6201),
    "goiânia": (-16.6869, -49.2648),
    "vitória": (-20.3155, -40.3128),
    # adicione outras variações se necessário
}

def _obter_coordenadas(cidade: str) -> Tuple[float, float]:
    chave = cidade.strip().lower()
    if chave not in _CAPITAIS:
        raise ValueError(f"Capital desconhecida: '{cidade}'. Nomes suportados: {', '.join(sorted(_CAPITAIS.keys()))}")
    return _CAPITAIS[chave]

def distancia_haversine_km(coord1: Tuple[float, float], coord2: Tuple[float, float]) -> float:
    """Calcula distância entre duas coordenadas (lat, lon) em km usando Haversine."""
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    # converter para radianos
    lat1_r, lon1_r = radians(lat1), radians(lon1)
    lat2_r, lon2_r = radians(lat2), radians(lon2)

    dlat = lat2_r - lat1_r
    dlon = lon2_r - lon1_r

    a = sin(dlat / 2.0)**2 + cos(lat1_r) * cos(lat2_r) * sin(dlon / 2.0)**2
    c = 2 * asin(sqrt(a))
    raio_terra_km = 6371.0088
    return c * raio_terra_km

def distancia_entre_capitais_km(origem: str, destino: str) -> float:
    """Retorna distância em km entre duas capitais (nomes)."""
    coord_o = _obter_coordenadas(origem)
    coord_d = _obter_coordenadas(destino)
    return distancia_haversine_km(coord_o, coord_d)