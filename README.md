# astar-romenia
Busca A de. Arad a Bucareste (Russell & Norvig, cap. 3),
feita em 6 fases na disciplina Engenharia de Software.

Aluno(a): Gustavo Borghi Gonçalves
# Busca A* no mapa da Romênia

Implementação didática do algoritmo de busca A* em Python, utilizando o mapa rodoviário da Romênia apresentado por Russell e Norvig. O projeto acompanha, em etapas, a construção da busca desde a consulta aos dados do mapa até a execução do algoritmo completo.

O exemplo principal procura um caminho entre Arad e Bucareste, utilizando o custo real das estradas e a distância em linha reta até Bucareste como heurística.

## Como rodar

É necessário ter Python 3 instalado. O projeto utiliza apenas recursos da biblioteca padrão do Python, sem dependências externas.

Na pasta raiz do repositório, execute:

```bash
python a_estrela.py
```

Para executar uma fase ou um desafio específico, use o nome do respectivo arquivo. Por exemplo:

```bash
python fase1_explorar.py
python desafio1.py
```

## Resultado

Para a busca de Arad até Bucareste, o algoritmo encontra:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

**Custo total: 418 km em 4 passos**, correspondente ao resultado apresentado na Figura 3.24 de Russell e Norvig.

O arquivo `a_estrela.py` também executa buscas a partir de outras cidades e apresenta os resultados sem o detalhamento de cada iteração.

## Referência

Russell, Stuart; Norvig, Peter. *Artificial Intelligence: A Modern Approach*, capítulo 3. O projeto utiliza o mapa da Figura 3.2, a heurística da Figura 3.22 e compara o resultado com a rota apresentada na Figura 3.24.

## Como funciona

A busca A* utiliza três valores:

- **g(n):** custo real acumulado desde a cidade de origem até o nó atual.
- **h(n):** estimativa da distância restante até Bucareste, calculada pela distância em linha reta.
- **f(n):** custo estimado do caminho, calculado pela soma de g(n) e h(n).

A fronteira mantém os nós que ainda podem ser explorados. A cada iteração, o algoritmo ordena essa lista pelo menor valor de f(n), retira o primeiro nó e verifica se ele é o destino. Caso não seja, registra a cidade como explorada e adiciona à fronteira seus vizinhos ainda não explorados.

## Fases

| Arquivo | Conteúdo |
|---|---|
| `mapa.py` | Dados do problema: mapa rodoviário da Romênia, custos das estradas e heurística de cada cidade até Bucareste. |
| `fase1_explorar.py` | Exploração dos dicionários, consulta de vizinhos, acesso às tuplas, contagem de estradas e consulta dos valores heurísticos. |
| `fase2_caminhos.py` | Funções para calcular o custo de uma estrada e de um caminho completo; apresentação dos valores g(n), h(n) e f(n). |
| `fase3_fronteira.py` | Construção dos nós, criação e manipulação da fronteira, expansão manual de Arad e Sibiu e ordenação pelo valor de f(n). |
| `fase4_expandir.py` | Expansão de nós por meio de função, controle das cidades exploradas e execução de rodadas manuais. |
| `fase5_busca.py` | Automatização da busca com `while`, seleção do nó de menor f(n), teste de objetivo e atualização da fronteira. |
| `a_estrela.py` | Implementação completa e reutilizável da busca A*, recebendo origem, destino, grafo e heurística como parâmetros. Inclui acompanhamento das iterações e testes com outras origens. |

## Desafios

Os arquivos de desafio reúnem exercícios complementares desenvolvidos ao longo das fases.

| Arquivo | Conteúdo |
|---|---|
| `desafio1.py` | Identificação de cidades com apenas uma estrada, cidades com heurística inferior a 200 km e a estrada mais longa do mapa. |
| `desafio2.py` | Cálculo do custo de um caminho alternativo de Arad a Bucareste e identificação da primeira cidade em que f(n) ultrapassa 418. |
| `desafio3.py` | Expansão manual de Sibiu, análise da fronteira e ordenação pelo custo acumulado g(n), relacionada à busca de custo uniforme. |
| `desafio4.py` | Ampliação das rodadas de expansão e análise da necessidade do teste de objetivo para interromper a busca. |
| `desafio5.py` | Comparação entre busca gulosa, teste de objetivo ao gerar um vizinho e o comportamento correto do A*. |
| `desafio6.py` | Experimento com heurística zero, comparação do número de iterações e buscas com origem em Lugoj, Mehadia e Eforie. |

## Estrutura do repositório

```text
astar-romenia/
├── mapa.py
├── fase1_explorar.py
├── fase2_caminhos.py
├── fase3_fronteira.py
├── fase4_expandir.py
├── fase5_busca.py
├── a_estrela.py
├── desafio1.py
├── desafio2.py
├── desafio3.py
├── desafio4.py
├── desafio5.py
├── desafio6.py
├── .gitignore
└── README.md
```
