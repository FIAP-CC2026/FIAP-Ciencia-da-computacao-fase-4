import math

COEF_PERDA = 0.0008      # perda por metro de cabo (a)
TAXA_CRESCIMENTO = 0.02  # 2% ao dia, mesma taxa usada no menu principal

# 1) perda de energia na rota
# a energia vai perdendo força conforme anda pelo cabo, então usei uma exponencial:
#   E(d) = E0 * e^(-a*d)    
#   perda = E0 * (1 - e^(-a*d))
#   eficiência = e^(-a*d) * 100
# E0 = energia enviada (kWh), d = distância da rota em metros (vem do dijkstra),
# a = perda por metro de cabo (usei 0.0008)
# derivando: dE/dd = -a * E0 * e^(-a*d), que é sempre negativa, ou seja,
# quanto maior a distância menos energia chega. então o menor caminho
# do dijkstra também é o que desperdiça menos energia

# modelo 1: perda e eficiência

def perda_na_rota(distancia, energia):
    # energia perdida (kWh) para enviar 'energia' por 'distancia' metros
    return energia * (1 - math.exp(-COEF_PERDA * distancia))


def eficiencia_da_rota(distancia, energia):
    # percentual da energia enviada que chega no destino
    if energia <= 0:
        return 100.0
    chegou = energia - perda_na_rota(distancia, energia)
    return chegou / energia * 100


def energia_necessaria_na_origem(distancia, consumo):
    return consumo / math.exp(-COEF_PERDA * distancia)

# 2) crescimento do consumo
#   C(t) = C0 * e^(k*t)
# C0 = consumo de hoje (kWh/dia), k = taxa ao dia (0.02 = 2%), t = dias
# a derivada C'(t) = k * C0 * e^(k*t) mostra que o consumo sobe cada vez mais rápido
# igualando C(t) com a geração G dá pra achar em quantos dias a energia acaba:
#   t = ln(G / C0) / k

def consumo_com_crescimento(consumo_atual, taxa, dias):
    # C(t) = C0 * e^(k*t)
    return consumo_atual * math.exp(taxa * dias)


def velocidade_do_crescimento(consumo_atual, taxa, dias):
    # C'(t) = k * C0 * e^(k*t), em kWh/dia a cada dia
    return taxa * consumo_atual * math.exp(taxa * dias)


def dias_ate_faltar_energia(consumo_atual, taxa, geracao):
    # t* = ln(G / C0) / k
    if consumo_atual >= geracao:
        return 0
    return math.log(geracao / consumo_atual) / taxa


# otimização: distribuição por prioridade

def modulos_ligados(modulos):
    return [c for c in modulos if modulos[c]["status"] != "manutenção"]


def consumo_dos_ligados(modulos):
    return sum(modulos[c]["consumo"] for c in modulos_ligados(modulos))


def distribuir_por_prioridade(modulos, energia_disponivel):
    ordem = sorted(modulos_ligados(modulos),
                   key=lambda c: (-modulos[c]["prioridade"], modulos[c]["consumo"]))
    atendidos = []
    cortados = []
    restante = energia_disponivel
    for c in ordem:
        if modulos[c]["consumo"] <= restante:
            restante -= modulos[c]["consumo"]
            atendidos.append(c)
        else:
            cortados.append(c)
    return atendidos, cortados, restante

def recomendacoes(modulos, geracao):
    dicas = []
    consumo = consumo_dos_ligados(modulos)

    if consumo > geracao:
        atendidos, cortados, _ = distribuir_por_prioridade(modulos, geracao)
        dicas.append(f"déficit de {consumo - geracao} kWh/dia: desligar temporariamente "
                     + ", ".join(cortados) + " (menor prioridade)")
    else:
        dias = dias_ate_faltar_energia(consumo, TAXA_CRESCIMENTO, geracao)
        dicas.append(f"com crescimento de {TAXA_CRESCIMENTO * 100:.0f}% ao dia, o consumo "
                     f"alcança a geração em cerca de {dias:.0f} dias: planejar expansão antes disso")

    maior_prioridade = max(m["prioridade"] for m in modulos.values())
    for c, m in modulos.items():
        if m["status"] != "ativo" and m["prioridade"] >= maior_prioridade - 1:
            dicas.append(f"{c} ({m['fixo'][0]}) é crítico e está em '{m['status']}': resolver primeiro")

    # maior consumidor da base
    ligados = modulos_ligados(modulos)
    if ligados and consumo > 0:
        maior = max(ligados, key=lambda c: modulos[c]["consumo"])
        parte = modulos[maior]["consumo"] / consumo * 100
        if parte > 25:
            dicas.append(f"{maior} usa {parte:.0f}% da energia: revisar equipamentos e horários de uso")

    # autonomia do armazenamento se a geração parar
    if "ARM" in modulos and consumo > 0:
        horas = modulos["ARM"]["capacidade"] / consumo * 24
        dicas.append(f"se a geração parar, o armazenamento mantém a base por cerca de {horas:.0f} horas")

    return dicas
