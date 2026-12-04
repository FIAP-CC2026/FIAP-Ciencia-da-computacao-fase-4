# grafo da colonia
def criar_lista_adjacencia(modulos, conexoes):
    # {"ARM": [("CTR", 80), ...]}, com todos os modulos como chave
    # modulos pode ser o dicionario MODULOS (usa so as chaves) ou uma lista de codigos
    lista = {}
    for codigo in modulos:
        lista[codigo] = []
    for a, b, distancia in conexoes:
        # conexao com modulo que nao existe e ignorada
        if a not in lista or b not in lista:
            continue
        # a rede nao tem direcao: a conexao vale nos dois sentidos
        lista[a].append((b, distancia))
        lista[b].append((a, distancia))
    return lista


def criar_matriz_adjacencia(modulos, conexoes):
    # devolve (ordem, matriz), com a distancia ou 0 se nao tem conexao
    ordem = list(modulos)
    posicao = {}
    for i in range(len(ordem)):
        posicao[ordem[i]] = i
    matriz = []
    for i in range(len(ordem)):
        matriz.append([0] * len(ordem))
    for a, b, distancia in conexoes:
        if a not in posicao or b not in posicao:
            continue
        matriz[posicao[a]][posicao[b]] = distancia
        matriz[posicao[b]][posicao[a]] = distancia
    return ordem, matriz


def dijkstra(lista, origem, destino):
    # devolve (distancia, caminho) ou (None, []) se nao tiver caminho
    # sem heapq: a cada passo procura na mao o modulo nao visitado mais perto
    if origem not in lista or destino not in lista:
        return None, []

    distancia = {}
    anterior = {}
    for modulo in lista:
        distancia[modulo] = None      # None = ainda nao alcancado
        anterior[modulo] = None
    distancia[origem] = 0
    nao_visitados = list(lista)

    while len(nao_visitados) > 0:
        # escolhe o nao visitado alcancado com a menor distancia
        atual = None
        for modulo in nao_visitados:
            if distancia[modulo] is None:
                continue
            if atual is None or distancia[modulo] < distancia[atual]:
                atual = modulo
        if atual is None:
            break                      # o que sobrou nao tem caminho desde a origem
        nao_visitados.remove(atual)
        if atual == destino:
            break

        # relaxamento: ver se passar por "atual" encurta o caminho dos vizinhos
        for vizinho, peso in lista[atual]:
            if vizinho not in nao_visitados:
                continue
            nova = distancia[atual] + peso
            if distancia[vizinho] is None or nova < distancia[vizinho]:
                distancia[vizinho] = nova
                anterior[vizinho] = atual

    if distancia[destino] is None:
        return None, []

    # monta o caminho de tras pra frente e inverte
    caminho = []
    modulo = destino
    while modulo is not None:
        caminho.append(modulo)
        modulo = anterior[modulo]
    caminho.reverse()
    return distancia[destino], caminho
