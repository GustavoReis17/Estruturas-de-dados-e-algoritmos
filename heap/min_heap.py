"""
Min-Heap

Árvore binária guardada num array em que cada pai é menor ou igual aos filhos,
então o menor valor está sempre na posição 0. 'insert' sobe o novo valor
(heapify up) e 'pop_min' tira a raiz e desce o último valor (heapify down).

Complexidade: O(log n) para insert e pop_min · O(n) espaço.
"""

class MinHeap:
    def __init__(self):
        # A árvore binária será representada como um simples array (lista).
        self.heap = []

    # ==========================================
    # FÓRMULAS DE ÍNDICE DA ÁRVORE NO ARRAY
    # ==========================================
    def _parent(self, index):
        return (index - 1) // 2

    def _left_child(self, index):
        return 2 * index + 1

    def _right_child(self, index):
        return 2 * index + 2

    # ==========================================
    # REBALANCEAMENTO PARA CIMA (Ao Inserir)
    # ==========================================
    def _heapify_up(self, index):
        # Caso base: Chegou na raiz, não tem mais para onde subir
        if index == 0:
            return

        parent_index = self._parent(index)

        # Se o nó atual for MENOR que o pai, eles estão na ordem errada (MinHeap).
        if self.heap[index] < self.heap[parent_index]:
            # Fazemos a troca (swap) dos valores
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]

            # Chamada recursiva: continua subindo a partir da nova posição (o índice do pai)
            self._heapify_up(parent_index)

    # ==========================================
    # REBALANCEAMENTO PARA BAIXO (Ao Remover)
    # ==========================================
    def _heapify_down(self, index):
        size = len(self.heap)
        left_index = self._left_child(index)
        right_index = self._right_child(index)

        # Assumimos inicialmente que o nó atual é o menor de todos
        smallest = index

        # Comparamos com o filho da esquerda. Se ele existir e for MENOR, ele vira o novo candidato.
        if left_index < size and self.heap[left_index] < self.heap[smallest]:
            smallest = left_index

        # Comparamos o candidato atual com o filho da direita. Se a direita for ainda MENOR, ele ganha.
        if right_index < size and self.heap[right_index] < self.heap[smallest]:
            smallest = right_index

        # Se o menor não for mais o nó que estamos analisando, precisamos fazer uma troca!
        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]

            # Chamada recursiva: continua descendo o nó na árvore
            self._heapify_down(smallest)

    # ==========================================
    # OPERAÇÕES PRINCIPAIS
    # ==========================================
    def insert(self, value):
        # 1. Adiciona o novo valor no final da árvore (final do array)
        self.heap.append(value)
        # 2. Faz ele "flutuar" para cima até achar a posição correta
        self._heapify_up(len(self.heap) - 1)

    def pop_min(self):
        if len(self.heap) == 0:
            raise IndexError("Heap is empty")

        # Se só tem 1 elemento, é só remover e retornar, sem precisar rebalancear
        if len(self.heap) == 1:
            return self.heap.pop()

        # 1. Guardamos a raiz atual (o menor elemento) para retornar no final
        root = self.heap[0]

        # 2. Pegamos o último elemento da árvore e jogamos ele lá no topo (raiz)
        # Isso quebra a regra do MinHeap temporariamente.
        self.heap[0] = self.heap.pop()

        # 3. Fazemos esse novo topo "afundar" até a posição correta dele
        self._heapify_down(0)

        return root


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    heap = MinHeap()

    print("1. Inserindo valores fora de ordem: [10, 4, 15, 1, 3]")
    for num in [10, 4, 15, 1, 3]:
        heap.insert(num)

    print(f"Estado interno do array (A raiz deve ser o 1): {heap.heap}")

    print("\n2. Removendo os mínimos (Eles devem sair em ordem crescente!):")
    resultado = []

    # Vamos dar pop em todo mundo até a heap esvaziar
    while len(heap.heap) > 0:
        menor = heap.pop_min()
        resultado.append(menor)

    print(f"Ordem de saída: {resultado}")

    if resultado == [1, 3, 4, 10, 15]:
        print("SUCESSO! O MinHeap ordenou tudo perfeitamente.")
    else:
        print("ERRO! A ordem de saída não está correta.")