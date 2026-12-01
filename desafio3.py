#1. Copie o Passo 4 e expanda Sibiu à mão. A fronteira ordenada deve ser: Rimnicu Vilcea(413), Fagaras(415),
# Timisoara(447), Zerind(449), Arad(646) e Oradea(671). Por que Arad apareceu? (A Fase 4 resolve.)


from mapa import mapa_romenia, heuristica_bucareste


# ----- FUNÇÃO 1: expandir um nó -----
def expandir_no(no, fronteira):
    _, g_atual, cidade_atual, caminho = no

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        novo_g = g_atual + custo_estrada
        novo_h = heuristica_bucareste[vizinho]
        novo_f = novo_g + novo_h
        novo_caminho = caminho + [vizinho]

        fronteira.append((novo_f, novo_g, vizinho, novo_caminho))


# ----- FUNÇÃO 2: ordenar a fronteira -----
def ordenar_fronteira(fronteira):
    fronteira.sort(key=lambda no: no[0])


# ----- FUNÇÃO 3: retirar o primeiro nó -----
def retirar_primeiro_no(fronteira):
    return fronteira.pop(0)


# ----- FUNÇÃO 4: mostrar um nó -----
def mostrar_no(no):
    f, g, cidade, caminho = no

    print('Nó retirado:', no)
    print(' f =', f, '| g =', g, '| cidade =', cidade, '| caminho =', caminho)


# ----- FUNÇÃO 5: mostrar a fronteira -----
def mostrar_fronteira(titulo, fronteira):
    print()
    print(titulo)

    for item in fronteira:
        print(' ', item)


# ----- PROGRAMA PRINCIPAL -----

# Criar nó inicial
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]

no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]

mostrar_fronteira('Fronteira no começo:', fronteira)


# Expandir Arad
no_atual = retirar_primeiro_no(fronteira)

print()
mostrar_no(no_atual)

mostrar_fronteira('Fronteira agora:', fronteira)

expandir_no(no_atual, fronteira)

mostrar_fronteira('Fronteira depois de expandir Arad:', fronteira)


# Ordenar e selecionar Sibiu
ordenar_fronteira(fronteira)

mostrar_fronteira('Fronteira ordenada pelo f:', fronteira)

proximo = retirar_primeiro_no(fronteira)

print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])

mostrar_no(proximo)

mostrar_fronteira('Fronteira agora:', fronteira)


# Expandir Sibiu
expandir_no(proximo, fronteira)

mostrar_fronteira('Fronteira depois de expandir Sibiu (ordem de inserção):', fronteira)


# Ordenar novamente
ordenar_fronteira(fronteira)

mostrar_fronteira('Fronteira final ordenada pelo f:', fronteira)




#2. Ordene por no[1] (o g) em vez de no[0]. Que nó sai primeiro? Esse critério é a busca de custo uniforme.

def ordenar_fronteira_por_g(fronteira):
    fronteira.sort(key=lambda no: no[1])
    print()
    print('Fronteira ordenada pelo g (posição 1 da tupla):')
    for item in fronteira:
        print(' ', item)
ordenar_fronteira_por_g(fronteira)