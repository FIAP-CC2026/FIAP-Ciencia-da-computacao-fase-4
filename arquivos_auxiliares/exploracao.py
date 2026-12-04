# exploracao da rede

# buscas
def bfs(lista, origem):
    if origem not in lista:
        return []
    visitados = [origem]
    fila = [origem]
    while len(fila) > 0:
        atual = fila.pop(0)
        for vizinho, distancia in lista[atual]:
            if vizinho not in visitados:
                visitados.append(vizinho)
                fila.append(vizinho)
    return visitados


def dfs(lista, origem):
    if origem not in lista:
        return []
    visitados = []
    pilha = [origem]
    while len(pilha) > 0:
        atual = pilha.pop()
        if atual in visitados:
            continue
        visitados.append(atual)
        for vizinho, distancia in reversed(lista[atual]):
            if vizinho not in visitados:
                pilha.append(vizinho)
    return visitados


# conectividade
def esta_conectada(lista):
    if len(lista) == 0:
        return True
    origem = list(lista)[0]
    return len(bfs(lista, origem)) == len(lista)


def sem_conexao(lista, a, b):
    nova = {}
    for modulo in lista:
        nova[modulo] = []
        for vizinho, distancia in lista[modulo]:
            if (modulo == a and vizinho == b) or (modulo == b and vizinho == a):
                continue
            nova[modulo].append((vizinho, distancia))
    return nova


def conexoes_criticas(lista):
    criticas = []
    vistas = []
    for a in lista:
        for b, distancia in lista[a]:
            if (b, a) in vistas:
                continue
            vistas.append((a, b))
            if b not in bfs(sem_conexao(lista, a, b), a):
                criticas.append((a, b))
    return criticas


# validacao
def validar_modulo(codigo, modulos):
    if not isinstance(codigo, str) or codigo == "":
        return False
    return codigo in modulos
