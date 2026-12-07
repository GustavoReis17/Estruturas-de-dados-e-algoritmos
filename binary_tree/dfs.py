from typing import Optional

# Classe padrão que representa cada "caixinha" (nó) da nossa Árvore Binária.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # Caso base 1: Se o nó for vazio (árvore vazia ou chegamos no fim de um caminho
        # sem achar a resposta), retornamos Falso.
        if not root:
            return False

        # Caso base 2: O nó é uma "folha"?
        # Sabemos que é folha quando não tem filho na direita (not root.right)
        # e não tem filho na esquerda (not root.left).
        # Se for uma folha, é o fim da linha. Basta verificar se o valor dela
        # é exatamente igual ao que sobrou do nosso objetivo (targetSum).
        if not root.right and not root.left and targetSum == root.val:
            return True

        # A RECURSÃO:
        # Se não for uma folha, nós descontamos o valor do nó atual do nosso alvo (targetSum - root.val).
        # Aí fazemos duas perguntas ao mesmo tempo e usamos o 'or' (ou) para uni-las:
        # 1. Filho da esquerda, você consegue resolver o resto dessa conta?
        # 2. Filho da direita, você consegue resolver o resto dessa conta?
        # Se QUALQUER um dos dois caminhos der certo (retornar True), o 'or' repassa o True para cima.
        return self.hasPathSum(root.left, targetSum - root.val) or \
               self.hasPathSum(root.right, targetSum - root.val)