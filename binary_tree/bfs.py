"""
LeetCode 102 · Binary Tree Level Order Traversal

Dada a raiz de uma árvore binária, retorne os valores nível por nível,
da esquerda para a direita. Usa busca em largura (BFS) com uma fila.

Complexidade: O(n) tempo · O(n) espaço.
"""

from typing import Optional, List
import collections


# Classe padrão que representa cada "caixinha" (nó) da nossa Árvore Binária.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[list[int]]:
        # Proteção inicial: se a árvore estiver vazia (sem raiz), retornamos uma lista vazia.
        if not root:
            return []

        # 'res' (resultado) vai guardar a nossa resposta final: uma lista de listas.
        res = []

        # 'q' (queue/fila) é a nossa fila de atendimento.
        # Usamos 'collections.deque' porque tirar o primeiro elemento dele (.popleft)
        # é super rápido, bem melhor do que usar uma lista normal do Python.
        q = collections.deque()

        # Colocamos o topo da árvore (a raiz) como o primeiro da fila.
        q.append(root)

        # O loop roda enquanto a fila não estiver vazia (ou seja, enquanto tiver nó para visitar).
        while q:
            # Esta lista vai guardar apenas os valores dos nós do nível atual.
            level = []

            # O GRANDE SEGREDO DO ALGORITMO:
            # Pegamos o tamanho exato da fila neste momento. Isso "congela" a quantidade
            # de nós que pertencem a este nível. Assim, os filhos que entrarem na fila
            # durante este loop só serão processados na próxima volta do 'while'.
            for i in range(len(q)):

                # Chamamos o primeiro da fila para ser atendido.
                node = q.popleft()

                # Guardamos o valor desse nó na lista do nível atual.
                level.append(node.val)

                # Se esse nó tiver um filho na esquerda, mandamos o filho para o final da fila.
                if node.left:
                    q.append(node.left)

                # Se esse nó tiver um filho na direita, mandamos para o final da fila também.
                if node.right:
                    q.append(node.right)

            # Terminamos de atender todo mundo do nível atual.
            # Pegamos a lista com os valores desse nível e guardamos no resultado final.
            res.append(level)

        return res