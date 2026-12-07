"""
Algoritmo de Dijkstra

Dado um grafo com pesos NÃO NEGATIVOS (dicionário de dicionários) e um nó de
partida, retorne a menor distância até cada nó. Nós inalcançáveis ficam com
distância infinita. Uma fila de prioridade (min-heap) escolhe sempre o nó
mais próximo ainda não resolvido.

Complexidade: O((V + E) log V) tempo · O(V) espaço.
"""

import heapq


def dijkstra(graph, start):
    # 1. LISTA DE ABERTOS (Fila de Prioridade / Min-Heap)
    # Guardamos tuplas no formato (distância, nó).
    # O heapq SEMPRE vai manter a menor distância na posição 0 da lista.
    min_heap = [(0, start)]

    # 2. TABELA DE DISTÂNCIAS
    # Inicializamos a distância de todos os nós como Infinito (float('inf')).
    distances = {node: float('inf') for node in graph}

    # A distância do ponto de partida para ele mesmo é sempre 0.
    distances[start] = 0

    # Enquanto ainda tivermos nós na nossa Lista de Abertos...
    while min_heap:
        # 3. VISITANDO O NÓ MAIS PRÓXIMO
        # Tira da fila o nó que tem a menor distância acumulada até agora.
        current_distance, current_node = heapq.heappop(min_heap)

        # OTIMIZAÇÃO (O "Falso Visitado"):
        # Como o heapq do Python não permite "atualizar" um valor lá dentro,
        # às vezes acabamos inserindo o mesmo nó duas vezes com distâncias diferentes.
        # Se a distância que saiu da fila for maior que a distância que já está na tabela,
        # significa que essa é uma informação velha. Apenas ignoramos (continue).
        if current_distance > distances[current_node]:
            continue

        # 4. OLHANDO OS VIZINHOS (Relaxamento das arestas)
        for neighbor, weight in graph[current_node].items():

            # Calculamos qual seria a distância total para chegar nesse vizinho
            # passando pelo caminho atual.
            distance = current_distance + weight

            # Se esse novo caminho calculado for mais rápido do que o caminho
            # que o vizinho tem anotado na Tabela de Distâncias dele:
            if distance < distances[neighbor]:
                # Atualizamos a Tabela com a nova menor distância
                distances[neighbor] = distance

                # Colocamos o vizinho com sua nova distância na Lista de Abertos
                # para ser explorado no futuro.
                heapq.heappush(min_heap, (distance, neighbor))

    # No final, retornamos a tabela completa com o menor caminho para todos os nós!
    return distances


# ==========================================
# TESTE DO ALGORITMO
# ==========================================
# O grafo é um Dicionário de Dicionários.
# A chave principal é o nó, e o valor é um dicionário com os vizinhos e o "peso" da aresta.
if __name__ == "__main__":
    graph = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }

    start_node = "A"
    distances = dijkstra(graph, start_node)

    # Vai imprimir: {'A': 0, 'B': 1, 'C': 3, 'D': 4}
    print(f"Distances from {start_node}: {distances}")