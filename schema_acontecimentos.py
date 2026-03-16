"""
Schema centralizado para acontecimentos e dataset.
Enum reduzido (7 categorias ortopédicas), CategoriaInfo/MAPA_CATEGORIAS,
Acontecimento (nome, categoria, descricao) e DatasetItem (paciente, nota, acontecimentos).
"""
from enum import Enum
from pydantic import BaseModel


class CategoriaAcontecimento(str, Enum):
    TRAUMA = "Trauma"
    PIORA = "Piora do problema"
    EMERGENCY = "Emergência"
    CIRURGIA_CONFIRMADA = "Cirurgia confirmada"
    CIRURGIA_FEITA = "Cirurgia já realizada"
    RECOMENDACAO_CIRURGIA = "Recomendação de cirurgia"
    DESISTENCIA = "Paciente desistiu de operar"


class CategoriaInfo(BaseModel):
    descricao: str
    quando_usar: str
    nao_usar: str
    exemplos: list[str]


MAPA_CATEGORIAS: dict[CategoriaAcontecimento, CategoriaInfo] = {
    CategoriaAcontecimento.TRAUMA: CategoriaInfo(
        descricao="Evento traumático, pancada ou lesão. Evento de trauma físico que causou ou agravou problema ortopédico.",
        quando_usar="Quedas, torções, acidentes, impactos.",
        nao_usar="Quando apenas há piora da dor sem trauma.",
        exemplos=[
            "Paciente caiu da escada e machucou o joelho",
            "Torção no tornozelo jogando futebol",
            "Acidente de moto com fratura",
        ],
    ),
    CategoriaAcontecimento.PIORA: CategoriaInfo(
        descricao="Aumento de dor, crise ou piora dos sintomas. Agravamento progressivo de um problema ortopédico.",
        quando_usar="Dor ou limitação piorando com o tempo. Talvez evento traumático que acarretou numa piora",
        nao_usar="Quando houve acidente ou trauma.",
        exemplos=[
            "Dor no joelho piorou nas últimas semanas",
            "Paciente relata aumento da dor lombar",
        ],
    ),
    CategoriaAcontecimento.EMERGENCY: CategoriaInfo(
        descricao="Situação ortopédica urgente que exige atendimento imediato.",
        quando_usar="Fraturas graves, incapacidade de andar, dor extrema.",
        nao_usar="Casos de acompanhamento ou dor moderada.",
        exemplos=[
            "Paciente não consegue ficar em pé devido à dor",
            "Suspeita de fratura após queda",
        ],
    ),
    CategoriaAcontecimento.CIRURGIA_CONFIRMADA: CategoriaInfo(
        descricao="Decisão de seguir adiante com a cirurgia.",
        quando_usar="Cirurgia marcada ou confirmada.",
        nao_usar="Quando cirurgia foi apenas sugerida.",
        exemplos=[
            "Cirurgia de joelho marcada para o próximo mês",
        ],
    ),
    CategoriaAcontecimento.CIRURGIA_FEITA: CategoriaInfo(
        descricao="Cirurgia ortopédica já realizada.",
        quando_usar="Paciente já passou pelo procedimento.",
        nao_usar="Quando cirurgia ainda será realizada.",
        exemplos=[
            "Paciente operou o joelho semana passada",
        ],
    ),
    CategoriaAcontecimento.RECOMENDACAO_CIRURGIA: CategoriaInfo(
        descricao="Médico recomendou cirurgia, mas ainda não foi confirmada.",
        quando_usar="Indicação médica sem decisão final.",
        nao_usar="Quando cirurgia já está marcada.",
        exemplos=[
            "Médico sugeriu cirurgia para o joelho",
        ],
    ),
    CategoriaAcontecimento.DESISTENCIA: CategoriaInfo(
        descricao="Paciente decidiu não realizar a cirurgia recomendada.",
        quando_usar="Paciente recusou cirurgia.",
        nao_usar="Quando cirurgia ainda está sendo avaliada.",
        exemplos=[
            "Paciente decidiu não operar",
        ],
    ),
}


class Acontecimento(BaseModel):
    nome: str
    categoria: CategoriaAcontecimento
    descricao: str


class DatasetItem(BaseModel):
    paciente: str
    nota: str
    acontecimentos: list[Acontecimento]
