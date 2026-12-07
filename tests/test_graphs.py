import math

from graphs.clone_graph import Solution as CloneGraph, construir_grafo, extrair_lista_adjacencia
from graphs.destination_city import Solution as DestinationCity
from graphs.dijkstra import dijkstra


# ---------- Dijkstra ----------

def test_dijkstra_menor_caminho():
    grafo = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    # A -> B -> C -> D (1 + 2 + 1 = 4) é mais curto que A -> C -> D (4 + 1 = 5)
    assert dijkstra(grafo, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}


def test_dijkstra_no_inalcancavel_fica_infinito():
    grafo = {"A": {"B": 2}, "B": {}, "C": {}}
    distancias = dijkstra(grafo, "A")
    assert distancias["B"] == 2
    assert math.isinf(distancias["C"])


def test_dijkstra_um_no_so():
    assert dijkstra({"A": {}}, "A") == {"A": 0}


# ---------- Destination City (LeetCode 1436) ----------

def test_destination_city_exemplos():
    solucao = DestinationCity()
    assert solucao.destCity([["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]) == "Sao Paulo"
    assert solucao.destCity([["B", "C"], ["D", "B"], ["C", "A"]]) == "A"
    assert solucao.destCity([["A", "Z"]]) == "Z"


# ---------- Clone Graph ----------

def test_clone_graph_mantem_as_conexoes():
    adjacencia = [[2, 4], [1, 3], [2, 4], [1, 3]]
    original = construir_grafo(adjacencia)
    clone = CloneGraph().cloneGraph(original)
    assert extrair_lista_adjacencia(clone) == adjacencia


def test_clone_graph_cria_nos_novos_na_memoria():
    original = construir_grafo([[2, 4], [1, 3], [2, 4], [1, 3]])
    clone = CloneGraph().cloneGraph(original)

    # Percorre os dois grafos juntos e garante que nenhum nó foi reaproveitado
    pilha, vistos = [(original, clone)], set()
    while pilha:
        no_original, no_clone = pilha.pop()
        if no_original.val in vistos:
            continue
        vistos.add(no_original.val)
        assert no_original is not no_clone
        assert no_original.val == no_clone.val
        pilha.extend(zip(no_original.neighbors, no_clone.neighbors))
    assert len(vistos) == 4


def test_clone_graph_vazio():
    assert CloneGraph().cloneGraph(None) is None
