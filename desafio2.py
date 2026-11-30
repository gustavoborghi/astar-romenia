#1. Calcule o custo de Arad → Timisoara → Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest (resposta: 733 km).
#2. Chame mostrar_g_h_f para esse caminho. Em que cidade o f passa de 418?

from fase2_caminhos import custo_do_caminho, custo_da_estrada, mostrar_g_h_f
from mapa import heuristica_bucareste, mapa_romenia

caminho_desafio = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']
print('Caminho Desafio:', ' -> '.join(caminho_desafio))
print(' custo =', custo_do_caminho(caminho_desafio), 'km')
print()

mostrar_g_h_f(caminho_desafio)

def f_maior(caminho):
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        if f > 418:
            return f, cidade
f,  cidade = f_maior(caminho_desafio)
print(f"A partir de {cidade} o f passa de 418km, com {f}km")