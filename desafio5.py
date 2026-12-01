
# -*- coding: utf-8 -*-
# desafio_fase5.py
# Experimentos da Fase 5: busca gulosa e teste de objetivo.

from mapa import mapa_romenia, heuristica_bucareste


# ----- FUNÇÃO 1: busca gulosa (somente h) -----
def busca_gulosa(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # Ordenar somente pela heurística
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Teste de objetivo ao retirar o nó
        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

    return None, float('inf')


# ----- FUNÇÃO 2: A* com teste de objetivo ao gerar o vizinho -----
def busca_teste_ao_gerar(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # Ordenar pelo f (g + h)
        fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada

                # Teste de objetivo ao gerar o vizinho
                if vizinho == objetivo:
                    return caminho + [vizinho], novo_g

                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

    return None, float('inf')


# ----- FUNÇÃO 3: mostrar o resultado -----
def mostrar_resultado(titulo, resultado):
    caminho, custo = resultado

    print()
    print(titulo)

    if caminho is not None:
        print('Caminho:', ' -> '.join(caminho))
        print('Custo:', custo, 'km')
        print('Passos:', len(caminho) - 1, 'estradas')
    else:
        print('Nenhum caminho encontrado.')


# ----- PROGRAMA PRINCIPAL -----

inicio = 'Arad'
objetivo = 'Bucharest'


# Experimento 1: busca gulosa
resultado_guloso = busca_gulosa(inicio, objetivo)

mostrar_resultado(
    'EXPERIMENTO 1 - BUSCA GULOSA (somente h)',
    resultado_guloso
)


# Experimento 2: teste de objetivo ao gerar o vizinho
resultado_geracao = busca_teste_ao_gerar(inicio, objetivo)

mostrar_resultado(
    'EXPERIMENTO 2 - TESTE DE OBJETIVO AO GERAR',
    resultado_geracao
)
