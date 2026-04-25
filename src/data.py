"""Dados-base do cenario de pouso da missao Aurora Siger."""


def build_modules():
    """Retorna os modulos cadastrados para a simulacao."""

    return [
        {
            "id": "MED-01",
            "tipo": "suporte_medico",
            "prioridade": 5,
            "combustivel": 24,
            "massa": 1400,
            "criticidade": 5,
            "tempo_chegada": "09:58",
            "sensores_ok": True,
        },
        {
            "id": "ENE-02",
            "tipo": "energia",
            "prioridade": 5,
            "combustivel": 47,
            "massa": 2100,
            "criticidade": 5,
            "tempo_chegada": "10:00",
            "sensores_ok": True,
        },
        {
            "id": "COM-03",
            "tipo": "comunicacao",
            "prioridade": 4,
            "combustivel": 44,
            "massa": 1500,
            "criticidade": 5,
            "tempo_chegada": "10:03",
            "sensores_ok": True,
        },
        {
            "id": "HAB-04",
            "tipo": "habitacao",
            "prioridade": 4,
            "combustivel": 62,
            "massa": 1850,
            "criticidade": 5,
            "tempo_chegada": "10:05",
            "sensores_ok": True,
        },
        {
            "id": "LOG-05",
            "tipo": "logistica",
            "prioridade": 4,
            "combustivel": 31,
            "massa": 2300,
            "criticidade": 4,
            "tempo_chegada": "10:08",
            "sensores_ok": False,
        },
        {
            "id": "LAB-06",
            "tipo": "laboratorio_cientifico",
            "prioridade": 3,
            "combustivel": 55,
            "massa": 1600,
            "criticidade": 4,
            "tempo_chegada": "10:12",
            "sensores_ok": True,
        },
    ]


def build_environment():
    """Retorna as condicoes simuladas de pouso."""

    return {
        "atmosfera_ok": True,
        "area_livre": True,
        "vento_lateral": 18,
        "tempestade_po": False,
        "limite_vento": 25,
        "temperatura_externa": -52,
    }
