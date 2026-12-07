# Bfs (breadth-first search) - busca em largura

## 1. A IDEIA CENTRAL (LEITURA POR NÍVEIS)

Enquanto o DFS mergulha até o fundo da árvore de uma vez, o BFS lê a árvore  
"de lado", andar por andar.  

Ele processa o Root (nível 1). Depois processa os filhos do Root da esquerda  
para a direita (nível 2). Depois os netos (nível 3), e assim por diante.  

## 2. COMO FUNCIONA: ABANDONANDO A RECURSÃO

Para fazer essa leitura horizontal, a recursão não serve mais. Precisamos  
controlar manualmente a ordem de quem será lido usando uma FILA (Queue), que  
segue a regra FIFO (First In, First Out - O primeiro a entrar é o primeiro a sair).  

O ciclo de vida no while é sempre:  
1. Tira o primeiro da fila (popleft).  
2. Verifica se é o cara que estamos procurando.  
3. Se não for, pega os filhos dele (esquerdo e direito) e joga pro FINAL da fila.  

Por que usar 'deque' da biblioteca collections?  
Porque fazer 'pop(0)' numa lista comum do Python é lento (O(N)), já que a  
memória precisa rearranjar todos os outros itens. O 'popleft()' do deque  
faz isso instantaneamente em O(1).  

## 3. A IMPLEMENTAÇÃO

```python
from collections import deque

def bfs(self, data):
    # Se a árvore estiver vazia, morre aqui
    if self.root is None:
        return False

    queue = deque()
    queue.append(self.root)

    while queue:
        # 1. Tira o primeiro elemento da fila
        node = queue.popleft()

        # 2. Confere se é quem queremos
        if node.val == data:
            return True

        # 3. Joga os filhos para o final da fila (esquerda primeiro)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    # Se a fila esvaziar e não achou, retorna False
    return False
```

## 4. RESUMO DE COMPLEXIDADE

- Tempo: O(N) — No pior caso, tem que visitar todos os nós da árvore.  
- Espaço: O(W) — Onde W é a largura máxima da árvore. No pior dos casos  
  (uma árvore perfeitamente cheia), o último nível tem metade de todos os nós  
  (N/2). Então, o espaço máximo gasto pela Fila na memória será O(N).
