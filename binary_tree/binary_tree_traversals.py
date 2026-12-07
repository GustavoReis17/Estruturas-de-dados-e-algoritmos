"""
Árvore Binária de Busca e seus percursos

Implementa insert e search numa árvore binária de busca (BST), busca por DFS
e por BFS, e os três percursos: preorder (raiz, esquerda, direita), inorder
(esquerda, raiz, direita, que devolve os valores ordenados) e postorder.

Complexidade: O(h) para insert e search, onde h é a altura · O(n) para os percursos.
"""

from collections import deque
from rich import print


# A "caixinha" básica que guarda o valor e aponta para os filhos.
class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self) -> None:
        # Quando a árvore nasce, ela está vazia (sem raiz).
        self.root = None

    # --- INSERÇÃO ---
    def insert(self, data):
        # Se a árvore estiver vazia, o novo dado vira a raiz.
        if self.root is None:
            self.root = Node(data)
        else:
            # Se já tem raiz, chamamos a função recursiva para achar o lugar certo.
            self._insert_recursive(data, self.root)

    def _insert_recursive(self, data, node):
        # REGRA DA ÁRVORE DE BUSCA (BST): Valores menores vão para a ESQUERDA.
        if data < node.data:
            if node.left is None:
                node.left = Node(data)
            else:
                self._insert_recursive(data, node.left)
        # Valores maiores (ou iguais) vão para a DIREITA.
        else:
            if node.right is None:
                node.right = Node(data)
            else:
                self._insert_recursive(data, node.right)

    # --- BUSCA OTIMIZADA (BST Search) ---
    def search(self, data):
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        if node is None:
            return False

        if node.data == data:
            return True

        # Como a árvore está organizada, nós não precisamos procurar em todos os lugares!
        # Se o alvo é menor, descartamos todo o lado direito e buscamos só na esquerda.
        elif data < node.data:
            return self._search_recursive(node.left, data)
        # Se for maior, descartamos a esquerda e buscamos só na direita.
        else:
            return self._search_recursive(node.right, data)

    # --- BUSCA EM PROFUNDIDADE (DFS Genérico) ---
    def dfs(self, data):
        return self._dfs_recursive(self.root, data)

    def _dfs_recursive(self, node, data):
        # Diferente da busca acima, esse DFS visita TODOS os nós de um galho
        # até o fundo antes de pular para o próximo galho.
        if node is None:
            return False

        if node.data == data:
            return True

        # Tenta achar no galho da esquerda. Se achar, repassa o True pra cima.
        if self._dfs_recursive(node.left, data):
            return True

        # Se não achou na esquerda, tenta no galho da direita.
        if self._dfs_recursive(node.right, data):
            return True

        return False

    # --- BUSCA EM LARGURA (BFS / Por Níveis) ---
    def bfs(self, data):
        if self.root is None:
            return False

        # Usamos a fila (queue). Quem entra primeiro, é checado primeiro.
        queue = deque()
        queue.append(self.root)

        while queue:
            # Tira o primeiro da fila
            node = queue.popleft()
            print(node.data)  # Apenas para visualizarmos a ordem no terminal

            if node.data == data:
                return True

            # Coloca os filhos no final da fila para serem checados depois
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return False

    # --- TRAVESSIAS (Como listar os nós da árvore) ---

    # 1. PREORDER (Raiz -> Esquerda -> Direita)
    # Ótimo para fazer uma cópia exata da árvore.
    def preorder_traversal(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result):
        if node:
            result.append(node.data)  # Visita a Raiz
            self._preorder_recursive(node.left, result)  # Desce na Esquerda
            self._preorder_recursive(node.right, result)  # Desce na Direita

    # 2. INORDER (Esquerda -> Raiz -> Direita)
    # Como é uma BST, essa travessia devolve os números em ORDEM CRESCENTE!
    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)  # Desce na Esquerda
            result.append(node.data)  # Visita a Raiz
            self._inorder_recursive(node.right, result)  # Desce na Direita

    # 3. POSTORDER (Esquerda -> Direita -> Raiz)
    # Ótimo para deletar a árvore (você apaga as folhas antes de apagar o pai).
    def postorder_traversal(self):
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result):
        if node:
            self._postorder_recursive(node.left, result)  # Desce na Esquerda
            self._postorder_recursive(node.right, result)  # Desce na Direita
            result.append(node.data)  # Visita a Raiz


# --- TESTANDO A ESTRUTURA ---
tree = BinaryTree()

# Vai montar a árvore organizando menores na esquerda e maiores na direita.
tree.insert(5)
tree.insert(3)
tree.insert(1)
tree.insert(10)
tree.insert(15)
tree.insert(7)
tree.insert(8)

print("Pre transversal:", tree.preorder_traversal())
print("inorder_transversal:", tree.inorder_traversal())  # Vai sair ordenado: 1, 3, 5, 7, 8, 10, 15
print("postorder_transversal:", tree.postorder_traversal())
print("DFS:", tree.dfs(15))
print("BFS:", tree.bfs(15))