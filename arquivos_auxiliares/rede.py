def criar_lista_adjacencia(modulos, conexoes):
    lista = {codigo: [] for codigo in modulos}

    for a, b, distancia in conexoes:
        if a not in lista or b not in lista:
            continue
        if not isinstance(distancia, (int, float)) or distancia < 0:
            continue

        lista[a].append((b, distancia))
        lista[b].append((a, distancia))

    return lista


def criar_matriz_adjacencia(modulos, conexoes):
    ordem = list(modulos)
    posicao = {codigo: indice for indice, codigo in enumerate(ordem)}
    matriz = [[0 for _ in ordem] for _ in ordem]

    for a, b, distancia in conexoes:
        if a not in posicao or b not in posicao:
            continue
        if not isinstance(distancia, (int, float)) or distancia < 0:
            continue

        i = posicao[a]
        j = posicao[b]
        matriz[i][j] = distancia
        matriz[j][i] = distancia

    return ordem, matriz


def dijkstra(lista, origem, destino):
    if not isinstance(lista, dict) or origem not in lista or destino not in lista:
        return None, []

    distancias = {codigo: None for codigo in lista}
    anteriores = {codigo: None for codigo in lista}
    visitados = []
    distancias[origem] = 0

    while True:
        atual = None
        menor_distancia = None

        for codigo in lista:
            distancia = distancias[codigo]
            if codigo in visitados or distancia is None:
                continue
            if menor_distancia is None or distancia < menor_distancia:
                atual = codigo
                menor_distancia = distancia

        if atual is None:
            break

        visitados.append(atual)
        if atual == destino:
            break

        for vizinho, peso in lista[atual]:
            if vizinho not in distancias or vizinho in visitados:
                continue
            nova_distancia = distancias[atual] + peso
            distancia_atual = distancias[vizinho]
            if distancia_atual is None or nova_distancia < distancia_atual:
                distancias[vizinho] = nova_distancia
                anteriores[vizinho] = atual

    if distancias[destino] is None:
        return None, []

    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anteriores[atual]
    caminho.reverse()

    return distancias[destino], caminho
