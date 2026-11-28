#Desafio1
#  Imprimir as cidades que têm exatamente 1 estrada
#  Imprimir as cidades com h(n) menor que 200km
#  Descubra qual é a estrada mais longa do mapa.

from mapa import mapa_romenia, heuristica_bucareste

print("As cidades com exatamente uma estrada são: ")

for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(cidade)
print()

print("As cidades com distância heuristica inferior a 200km são: ")
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade)
print()


maior_distancia = 0
saida = 0
chegada = 0

for cidade in mapa_romenia:
    for cidade2, distancia in mapa_romenia[cidade]:
        if distancia > maior_distancia:
            maior_distancia = distancia
            saida = cidade
            chegada = cidade2
        
                
print(f"A maior estrada do mapa é {saida} -> {chegada} e tem {maior_distancia}km")

