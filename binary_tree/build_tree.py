"""
LeetCode 106 · Construct Binary Tree from Inorder and Postorder Traversal

Dados os percursos inorder e postorder de uma árvore (valores únicos),
reconstrua a árvore. O último do postorder é sempre a raiz, e a posição
dela no inorder separa a subárvore da esquerda da subárvore da direita.

Complexidade: O(n²) tempo no pior caso, por causa do index() e dos fatiamentos
(com um dicionário de índices daria para chegar a O(n)) · O(n) espaço de recursão.
"""

# Classe padrão que representa cada "caixinha" (nó) da nossa Árvore Binária.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder, postorder):
        # Caso base: se qualquer uma das listas estiver vazia, significa que
        # não há mais nós para processar neste caminho. Retornamos None.
        if not inorder or not postorder:
            return None

        # O SEGREDO DO POSTORDER:
        # A travessia postorder sempre visita na ordem: Esquerda -> Direita -> Raiz.
        # Ou seja, o ÚLTIMO elemento da lista postorder é SEMPRE a raiz principal.
        # Usamos o .pop() para arrancar esse último elemento e já transformá-lo em um nó.
        root = TreeNode(postorder.pop())

        # O SEGREDO DO INORDER:
        # A travessia inorder sempre visita na ordem: Esquerda -> Raiz -> Direita.
        # Se acharmos a posição (índice) da nossa raiz dentro da lista inorder,
        # saberemos que TUDO à esquerda dela pertence ao lado esquerdo da árvore,
        # e TUDO à direita pertence ao lado direito.
        inorder_index = inorder.index(root.val)

        # A REGRA DE OURO (Por que a direita vem primeiro?):
        # Como estamos usando 'postorder.pop()', estamos lendo a lista de trás pra frente.
        # O inverso de (Esquerda -> Direita -> Raiz) é (Raiz -> Direita -> Esquerda).
        # Por isso, nós OBRIGATORIAMENTE temos que construir o lado DIREITO primeiro.
        # Passamos para a recursão apenas o pedaço da lista inorder que está à direita da raiz.
        root.right = self.buildTree(inorder[inorder_index + 1:], postorder)

        # Depois que toda a árvore da direita for construída (e os elementos consumidos do postorder),
        # nós construímos o lado ESQUERDO, passando o pedaço da lista inorder à esquerda da raiz.
        root.left = self.buildTree(inorder[:inorder_index], postorder)

        # Retornamos a árvore (ou subárvore) totalmente montada.
        return root