# modulos da colonia, a tupla guarda o que nao muda (nome e funcao)

MODULOS = {
    "ARM": {"fixo": ("Armazenamento de energia", "guarda a energia produzida pela base"),
            "consumo": 15, "prioridade": 5, "capacidade": 500, "comunicacao": "alta", "status": "ativo"},
    "CTR": {"fixo": ("Centro de controle", "monitora e coordena as operações"),
            "consumo": 40, "prioridade": 5, "capacidade": 40, "comunicacao": "alta", "status": "ativo"},
    "OXI": {"fixo": ("Produção de oxigênio", "gera e distribui oxigênio"),
            "consumo": 80, "prioridade": 5, "capacidade": 60, "comunicacao": "média", "status": "ativo"},
    "HAB": {"fixo": ("Habitação", "acomoda a tripulação"),
            "consumo": 60, "prioridade": 4, "capacidade": 30, "comunicacao": "média", "status": "ativo"},
    "MED": {"fixo": ("Suporte médico", "atendimento e saúde da tripulação"),
            "consumo": 35, "prioridade": 4, "capacidade": 25, "comunicacao": "alta", "status": "ativo"},
    "AGR": {"fixo": ("Agricultura", "produção de alimentos"),
            "consumo": 70, "prioridade": 3, "capacidade": 80, "comunicacao": "baixa", "status": "manutenção"},
    "LAB": {"fixo": ("Laboratório científico", "pesquisa de materiais marcianos"),
            "consumo": 50, "prioridade": 2, "capacidade": 20, "comunicacao": "média", "status": "ativo"},
    "COM": {"fixo": ("Comunicação", "troca de dados entre módulos e com a Terra"),
            "consumo": 30, "prioridade": 3, "capacidade": 10, "comunicacao": "alta", "status": "alerta"},
}

# conexoes: (modulo a, modulo b, distancia em metros)
CONEXOES = [
    ("ARM", "CTR", 80),
    ("ARM", "OXI", 60),
    ("ARM", "HAB", 120),
    ("OXI", "HAB", 50),
    ("HAB", "MED", 40),
    ("HAB", "AGR", 90),
    ("CTR", "LAB", 70),
    ("CTR", "MED", 110),
    ("LAB", "AGR", 100),
    ("CTR", "COM", 60),
]

STATUS = ["ativo", "manutenção", "alerta"]

# energia gerada por dia (kWh)
GERACAO_DIARIA = 450
