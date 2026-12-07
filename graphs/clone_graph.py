"""
LeetCode 133 · Clone Graph (Clonar Grafo)

Dada uma referência de um nó em um grafo não direcionado e conectado.
Retorna uma cópia profunda (clone) do grafo.

Cada nó no grafo contém um valor (int) e uma lista (List[Node]) de seus vizinhos.

Formato do caso de teste:
Para simplificar, o valor de cada nó é o mesmo que seu índice (indexado a partir de 1).
Por exemplo, o primeiro nó tem valor val == 1, o segundo nó tem valor val == 2 e assim por diante.
O grafo é representado no caso de teste usando uma lista de adjacência.

Uma lista de adjacência é uma coleção de listas não ordenadas usada para representar um grafo finito.
Cada lista descreve o conjunto de vizinhos de um nó no grafo.

O nó fornecido será sempre o primeiro nó com val = 1.
Você deve retornar a cópia do nó fornecido como uma referência ao grafo clonado.

Complexidade: O(V + E) tempo · O(V) espaço (fila da BFS e dicionário com os clones).
"""

from typing import Optional
from collections import deque

# Estrutura base do Nó em Python para você usar na sua solução
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # 1. Caso base: se receber um grafo vazio (None), já retorna None.
        if not node:
            return node

        # 2. Inicializamos a fila (deque) da Busca em Largura (BFS)
        # colocando o primeiro nó original para ser processado.
        q = deque([node])

        # 3. Dicionário que guarda os nós que já criamos um clone.
        # Funciona como o nosso array de "Visitados" e evita loops infinitos.
        clones = {}

        # Já criamos o clone do primeiríssimo nó e guardamos no dicionário.
        # Chave: valor do nó / Valor: Objeto Node clonado (sem vizinhos ainda).
        clones[node.val] = Node(node.val, [])

        # 4. Início da BFS: o loop roda enquanto tivermos nós na fila.
        while q:
            # Tira o primeiro nó original da fila.
            curr = q.popleft()

            # Pega o clone desse nó atual que já foi criado anteriormente no dicionário.
            curr_clone = clones[curr.val]

            # 5. Explora todos os vizinhos do nó original atual.
            for n in curr.neighbors:

                # Se o valor desse vizinho ainda NÃO está no dicionário (O(1))...
                if n.val not in clones:
                    # ...significa que é a primeira vez que vemos ele!
                    # Criamos um clone dele e adicionamos no dicionário.
                    clones[n.val] = Node(n.val, [])
                    # E como ele é novo, colocamos o nó original dele na fila
                    # para explorarmos os vizinhos dele mais tarde.
                    q.append(n)

                # Independentemente de ser novo ou não, nós pegamos o clone desse vizinho
                # (que com certeza já existe no dicionário a essa altura)
                # e conectamos na lista de vizinhos do nosso 'curr_clone'.
                curr_clone.neighbors.append(clones[n.val])

        # No final, o dicionário terá todos os clones conectados.
        # Nós retornamos o clone do nó raiz (que tem o valor do nó original passado como argumento).
        return clones[node.val]


# ==========================================
# FUNÇÕES AUXILIARES DE TESTE (Fora da classe)
# ==========================================

def construir_grafo(lista_adjacencia: list[list[int]]) -> Optional['Node']:
    """Cria um grafo real a partir de uma lista de adjacência do LeetCode"""
    if not lista_adjacencia:
        return None

    # Cria todos os nós primeiro (sem vizinhos)
    nos = {i + 1: Node(i + 1) for i in range(len(lista_adjacencia))}

    # Conecta os vizinhos
    for i, vizinhos in enumerate(lista_adjacencia):
        nos[i + 1].neighbors = [nos[v] for v in vizinhos]

    return nos[1]  # Retorna o primeiro nó (val = 1)


def extrair_lista_adjacencia(node: Optional['Node']) -> list[list[int]]:
    """Lê um grafo e transforma de volta em lista para podermos imprimir e conferir"""
    if not node:
        return []

    visitados = set()
    fila = deque([node])
    resultado = {}

    while fila:
        atual = fila.popleft()
        if atual.val not in visitados:
            visitados.add(atual.val)
            # Salva os valores dos vizinhos desse nó
            resultado[atual.val] = [n.val for n in atual.neighbors]

            for vizinho in atual.neighbors:
                if vizinho.val not in visitados:
                    fila.append(vizinho)

    # Retorna as listas de vizinhos ordenadas pelo número do nó (1, 2, 3...)
    return [resultado[i] for i in sorted(resultado.keys())]


# ==========================================
# EXECUÇÃO DOS TESTES (Indentação corrigida)
# ==========================================
if __name__ == "__main__":
    # Teste: Grafo com 4 nós formando um quadrado.
    # Nó 1 se conecta com 2 e 4
    # Nó 2 se conecta com 1 e 3
    # Nó 3 se conecta com 2 e 4
    # Nó 4 se conecta com 1 e 3
    lista_original = [[2, 4], [1, 3], [2, 4], [1, 3]]

    # 1. Montamos o grafo original
    grafo_original = construir_grafo(lista_original)

    # 2. Rodamos a sua solução para clonar
    solucao = Solution()
    grafo_clonado = solucao.cloneGraph(grafo_original)

    # 3. Verificamos os resultados
    print("--- RESULTADOS DO CLONE GRAPH ---")
    print(f"Lista Esperada:   {lista_original}")
    print(f"Lista do Clone:   {extrair_lista_adjacencia(grafo_clonado)}")

    # 4. Prova real: Os valores e conexões são iguais, mas eles são OBJETOS diferentes na memória?
    print("\n--- PROVA DE MEMÓRIA (Deep Copy) ---")
    print(f"ID do nó 1 original na memória: {id(grafo_original)}")
    print(f"ID do nó 1 clonado na memória:  {id(grafo_clonado)}")

    if id(grafo_original) != id(grafo_clonado):
        print("✅ SUCESSO! O grafo foi clonado corretamente em um novo espaço de memória.")
    else:
        print("❌ ERRO! Você apenas retornou o mesmo grafo original.")