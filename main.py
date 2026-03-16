import random

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print(f'Visitando nó {start}')

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

'''
grafo = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B', 'H'],
    'F': ['C'],
    'G': ['C'],
    'H': ['E']
}
'''

def gerar_grafo(num_nos=1000, max_conexoes=3):
    grafo = {}

    # cria os nós
    for i in range(num_nos):
        no = f"N{i}"
        grafo[no] = []

    # cria conexões aleatórias
    for i in range(num_nos):
        no = f"N{i}"

        quantidade = random.randint(1, max_conexoes)

        for _ in range(quantidade):
            destino = f"N{random.randint(0, num_nos - 1)}"

            if destino != no and destino not in grafo[no]:
                grafo[no].append(destino)

                # garante que o grafo seja bidirecional
                if no not in grafo[destino]:
                    grafo[destino].append(no)

    return grafo


grafo = gerar_grafo(100000)


dfs(grafo, 'N1')