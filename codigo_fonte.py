# SIGIC - arquivo principal (python codigo_fonte.py)

import os
import sys

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arquivos_auxiliares"))

import rede
import exploracao
import modelagem_energia
from dados_colonia import MODULOS, CONEXOES, GERACAO_DIARIA

ORIGEM_ENERGIA = "ARM"


# funcoes de apoio

def ler(mensagem):
    try:
        return input(mensagem).strip()
    except EOFError:
        return "0"


def pendente():
    print("essa parte ainda não foi implementada")


def nome(codigo):
    return MODULOS[codigo]["fixo"][0]


def escolher_modulo(mensagem):
    print("módulos: " + ", ".join(MODULOS))
    codigo = ler(mensagem).upper()
    valido = exploracao.validar_modulo(codigo, MODULOS)
    if valido is None:
        valido = codigo in MODULOS
    if not valido:
        print("módulo não encontrado: " + codigo)
        return None
    return codigo


def montar_lista(conexoes):
    return rede.criar_lista_adjacencia(MODULOS, conexoes)


def mostrar_caminho(distancia, caminho):
    if distancia is None:
        print("não existe caminho entre esses módulos")
    else:
        print(" -> ".join(caminho) + f"  ({distancia} m)")


# opcoes do menu

def visualizar_rede():
    print("\nconexões da colônia (distância em metros):")
    for a, b, d in CONEXOES:
        print(f"  {a} ---- {b}   {d} m")

    lista = montar_lista(CONEXOES)
    if lista is None:
        pendente()
        return
    print("\nlista de adjacência:")
    for codigo, vizinhos in lista.items():
        conexoes = ", ".join(f"{vizinho} ({distancia} m)"
                             for vizinho, distancia in vizinhos)
        print(f"  {codigo}: {conexoes or 'sem conexões'}")

    resultado = rede.criar_matriz_adjacencia(MODULOS, CONEXOES)
    if resultado is None:
        pendente()
        return
    ordem, matriz = resultado
    print("\nmatriz de adjacência:")
    print("     " + "".join(f"{c:>5}" for c in ordem))
    for i in range(len(ordem)):
        print(f"{ordem[i]:>5}" + "".join(f"{v:>5}" for v in matriz[i]))


def consultar_modulo():
    codigo = escolher_modulo("código do módulo: ")
    if codigo is None:
        return
    m = MODULOS[codigo]
    print(f"\n{codigo} - {m['fixo'][0]}: {m['fixo'][1]}")
    print(f"consumo: {m['consumo']} kWh/dia | prioridade: {m['prioridade']} | capacidade: {m['capacidade']} kWh")
    print(f"comunicação: {m['comunicacao']} | status: {m['status']}")
    vizinhos = []
    for a, b, d in CONEXOES:
        if a == codigo:
            vizinhos.append(f"{b} ({d} m)")
        elif b == codigo:
            vizinhos.append(f"{a} ({d} m)")
    print("ligado a: " + ", ".join(vizinhos))


def caminho_minimo():
    origem = ler(f"origem (enter = {ORIGEM_ENERGIA}): ").upper() or ORIGEM_ENERGIA
    if origem not in MODULOS:
        print("módulo não encontrado: " + origem)
        return
    destino = escolher_modulo("destino: ")
    if destino is None:
        return
    lista = montar_lista(CONEXOES)
    resultado = rede.dijkstra(lista, origem, destino) if lista is not None else None
    if resultado is None:
        pendente()
        return
    print(f"\nmelhor rota de {nome(origem)} até {nome(destino)}:")
    mostrar_caminho(*resultado)


def explorar_rede():
    origem = escolher_modulo("começar a exploração por qual módulo? ")
    if origem is None:
        return
    lista = montar_lista(CONEXOES)
    largura = exploracao.bfs(lista, origem) if lista is not None else None
    profundidade = exploracao.dfs(lista, origem) if lista is not None else None
    if largura is None or profundidade is None:
        pendente()
        return
    print("BFS (largura):     " + " -> ".join(largura))
    print("DFS (profundidade): " + " -> ".join(profundidade))
    conectada = exploracao.esta_conectada(lista)
    if conectada is not None:
        print("todos os módulos estão conectados" if conectada else "atenção: existem módulos isolados")


def conexoes_criticas():
    lista = montar_lista(CONEXOES)
    criticas = exploracao.conexoes_criticas(lista) if lista is not None else None
    if criticas is None:
        pendente()
        return
    if len(criticas) == 0:
        print("nenhuma conexão crítica: a rede tem caminho alternativo para tudo")
        return
    print("conexões críticas (se caírem, isolam algum módulo):")
    for a, b in criticas:
        print(f"  {a} ---- {b}")


def simular_manutencao():
    # tira o modulo da rede e recalcula as rotas
    codigo = escolher_modulo("qual módulo entra em manutenção? ")
    if codigo is None:
        return
    if codigo == ORIGEM_ENERGIA:
        print("sem o armazenamento a base fica sem energia: cenário crítico")
        return
    restantes = [c for c in CONEXOES if codigo not in (c[0], c[1])]
    lista = montar_lista(restantes)
    if lista is None:
        pendente()
        return
    del lista[codigo]

    print(f"\nsimulação: {nome(codigo)} fora da rede")
    for destino in MODULOS:
        if destino in (codigo, ORIGEM_ENERGIA):
            continue
        resultado = rede.dijkstra(lista, ORIGEM_ENERGIA, destino)
        if resultado is None:
            pendente()
            return
        distancia, caminho = resultado
        if distancia is None:
            print(f"  {destino}: SEM ENERGIA (isolado)")
        else:
            print(f"  {destino}: " + " -> ".join(caminho) + f" ({distancia} m)")


def analisar_energia():
    destino = escolher_modulo("enviar energia do armazenamento para qual módulo? ")
    if destino is None:
        return
    lista = montar_lista(CONEXOES)
    resultado = rede.dijkstra(lista, ORIGEM_ENERGIA, destino) if lista is not None else None
    if resultado is None or resultado[0] is None:
        pendente()
        return
    distancia = resultado[0]
    energia = MODULOS[destino]["consumo"]
    perda = modelagem_energia.perda_na_rota(distancia, energia)
    eficiencia = modelagem_energia.eficiencia_da_rota(distancia, energia)
    if perda is None or eficiencia is None:
        pendente()
        return
    print(f"rota de {distancia} m enviando {energia} kWh: perda de {perda:.2f} kWh, eficiência de {eficiencia:.1f}%")

    total = sum(m["consumo"] for m in MODULOS.values())
    futuro = modelagem_energia.consumo_com_crescimento(total, 0.02, 30)
    if futuro is not None:
        print(f"consumo hoje: {total} kWh/dia | em 30 dias crescendo 2% ao dia: {futuro:.0f} kWh/dia")

    dicas = modelagem_energia.recomendacoes(MODULOS, GERACAO_DIARIA)
    if dicas is not None:
        print("recomendações:")
        for d in dicas:
            print("  - " + d)


def eficiencia_operacional():
    ligados = [c for c in MODULOS if MODULOS[c]["status"] != "manutenção"]
    consumo = sum(MODULOS[c]["consumo"] for c in ligados)
    uso = consumo / GERACAO_DIARIA * 100
    print(f"\ngeração: {GERACAO_DIARIA} kWh/dia | consumo dos módulos ligados: {consumo} kWh/dia ({uso:.1f}% da geração)")
    if consumo > GERACAO_DIARIA:
        print("ALERTA: a base consome mais do que gera")
    elif uso > 85:
        print("atenção: pouca sobra de energia")
    else:
        print(f"sobra de {GERACAO_DIARIA - consumo} kWh/dia para armazenar")

    # prioridade maior primeiro, empate pelo menor consumo
    ordem = sorted(MODULOS, key=lambda c: (-MODULOS[c]["prioridade"], MODULOS[c]["consumo"]))
    print("\nprioridade de atendimento:")
    for c in ordem:
        m = MODULOS[c]
        print(f"  {m['prioridade']}  {c}  {m['fixo'][0]:<26} {m['status']}")


def menu():
    print("\n===== SIGIC - AURORA SIGER =====")
    print("1 - visualizar a rede")
    print("2 - consultar módulo")
    print("3 - caminho mínimo (Dijkstra)")
    print("4 - explorar a rede (BFS e DFS)")
    print("5 - conexões críticas")
    print("6 - simular módulo em manutenção")
    print("7 - modelagem energética")
    print("8 - eficiência operacional")
    print("0 - sair")


def main():
    while True:
        menu()
        op = ler("opção: ")
        if op == "1":
            visualizar_rede()
        elif op == "2":
            consultar_modulo()
        elif op == "3":
            caminho_minimo()
        elif op == "4":
            explorar_rede()
        elif op == "5":
            conexoes_criticas()
        elif op == "6":
            simular_manutencao()
        elif op == "7":
            analisar_energia()
        elif op == "8":
            eficiencia_operacional()
        elif op == "0":
            print("encerrando o SIGIC")
            break
        else:
            print("opção inválida")


if __name__ == "__main__":
    main()
