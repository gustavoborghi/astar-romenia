
# -*- coding: utf-8 -*-
#1. Troque a heurística por zero: crie h_zero = {c: 0 for c in mapa_romenia} e passe-a para a
#busca. O custo continua 418 km, mas o número de iterações sobe de 6 para 14. Isso é a busca de custo
#uniforme: a heurística serve para economizar trabalho.
#2. Rode a partir de Lugoj, Mehadia e Eforie e confira os custos no mapa da Figura 3.2.
#3. Conte quantas vezes o laço roda e imprima no resultado

from mapa import mapa_romenia, heuristica_bucareste


def resumo_fronteira(fronteira):
    return ', '.join(
        f'{cidade}({f})' for f, g, cidade, caminho in fronteira
    )


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Busca de {inicio} para {objetivo} ---')

    while fronteira:
        iteracao += 1
        fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(
                f'{iteracao}. Expandindo: {cidade_atual} | '
                f'g(n)={g_atual}, h(n)={heuristica[cidade_atual]} '
                f'-> f(n)={f_atual}'
            )

        if cidade_atual == objetivo:
            return caminho, g_atual, iteracao

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print(' fronteira:', resumo_fronteira(fronteira))

    return None, float('inf'), iteracao


def mostrar_resultado(origem, objetivo, caminho, custo, iteracoes):
    print()
    print(f'--- Resultado: {origem} -> {objetivo} ---')

    if caminho is not None:
        print('Caminho:', ' -> '.join(caminho))
        print('Custo:', custo, 'km')
        print('Passos:', len(caminho) - 1, 'estradas')
    else:
        print('Nenhum caminho encontrado.')

    print('Iterações:', iteracoes)


def main():

    caminho, custo, iteracoes = busca_a_estrela(
        'Arad',
        'Bucharest',
        mapa_romenia,
        heuristica_bucareste
    )

    mostrar_resultado(
        'Arad', 'Bucharest', caminho, custo, iteracoes
    )

    h_zero = {c: 0 for c in mapa_romenia}

    caminho, custo, iteracoes = busca_a_estrela(
        'Arad',
        'Bucharest',
        mapa_romenia,
        h_zero,
        mostrar=False
    )

    mostrar_resultado(
        'Arad (heurística zero)',
        'Bucharest',
        caminho,
        custo,
        iteracoes
    )

    print()
    print('--- Outras origens ---')

    for origem in ['Lugoj', 'Mehadia', 'Eforie']:
        caminho, custo, iteracoes = busca_a_estrela(
            origem,
            'Bucharest',
            mapa_romenia,
            heuristica_bucareste,
            mostrar=False
        )

        mostrar_resultado(
            origem, 'Bucharest', caminho, custo, iteracoes
        )


if __name__ == '__main__':
    main()
