# Dfs (depth-first search) - busca em profundidade

## 1. A RELAÇÃO DO DFS COM PREORDER, INORDER E POSTORDER

Você não estava maluco: o DFS é exatamente a mesma mecânica que usamos nos  
traversals (Preorder, Inorder, Postorder).  

A diferença é o objetivo:  
- Nos Traversals, queríamos ler a árvore inteira e salvar num array.  
- No DFS de busca, queremos encontrar um valor específico. Assim que  
  encontrarmos, paramos a execução e retornamos True.  

O DFS clássico vai descer até o talo pelo caminho da esquerda. Se não achar  
nada e bater no fundo (None), ele volta um passo e tenta o caminho da direita.  

## 2. COMO O CÓDIGO FUNCIONA (O TRUQUE DO SHORT-CIRCUIT)

Diferente da Binary Search Tree (BST), onde a gente sabia se o número estava  
pra esquerda ou pra direita (porque estava ordenado), numa Árvore Binária  
comum a gente não sabe onde o dado está. Temos que vasculhar tudo.  

A lógica é:  
1. O nó atual é vazio? Retorna False (Bateu no fundo).  
2. O nó atual tem o valor que eu quero? Retorna True (Achou!).  
3. Não é o valor? Então procura na esquerda inteira. Se a esquerda retornar  
   True, repassa esse True pra cima e finaliza.  
4. A esquerda não achou? Procura na direita inteira. Se achar, repassa pra cima.  
5. Vasculhou os dois lados e nada? Retorna False.  

## 3. A IMPLEMENTAÇÃO

```python
def dfs(self, val):
    return self._dfs_recursive(self.root, val)

def _dfs_recursive(self, node, val):
    # Caso 1: Bateu no final do caminho e não achou
    if not node:
        return False

    # Caso 2: Achou o valor no nó atual
    if node.val == val:
        return True

    # Caso 3: Procura no galho da esquerda.
    # Se achar, já corta a execução e devolve True.
    if self._dfs_recursive(node.left, val):
        return True

    # Caso 4: Se não estava na esquerda, tenta o galho da direita.
    if self._dfs_recursive(node.right, val):
        return True

    # Se chegou até aqui, não está em nenhum dos galhos
    return False
```
