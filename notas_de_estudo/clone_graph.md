# Clone graph - clonagem de grafo

## 1. A IDEIA CENTRAL (CÓPIA PROFUNDA)

Fazer uma cópia profunda (deep copy) de um grafo significa que não podemos  
simplesmente apontar para os nós antigos. Precisamos criar novas "caixinhas"  
(clones) em novos espaços de memória, mas mantendo exatamente as mesmas conexões.  

## 2. O GRANDE DESAFIO: CICLOS INFINITOS

Diferente de uma Árvore, um Grafo pode ter ciclos (ex: o Nó 1 aponta para o 2,  
que aponta para o 3, que aponta de volta para o 1). Se tentarmos clonar isso  
sem nenhum controle, o algoritmo vai ficar rodando para sempre.  

A solução é usar um Dicionário (Hash Map) no formato {Nó Original : Nó Clone}.  
Ele funciona como o array de "Visitados" (para evitar o loop infinito) e nos dá  
acesso instantâneo O(1) ao clone para conectarmos os vizinhos corretamente.  

## 3. A IMPLEMENTAÇÃO (BFS + HASH MAP)

```python
from collections import deque

class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def cloneGraph(self, node: 'Node') -> 'Node':
    # Se o grafo for vazio, morre aqui
    if not node:
        return None

    # Inicializa o dicionário já com o clone do primeiro nó
    clones = {node: Node(node.val, [])}

    # Fila da BFS começa com o nó original
    q = deque([node])

    while q:
        # 1. Tira o nó atual da fila e pega o seu clone
        curr = q.popleft()
        curr_clone = clones[curr]

        # 2. Explora os vizinhos
        for n in curr.neighbors:
            if n not in clones:
                # Se ainda não foi visitado, clona e põe na fila
                clones[n] = Node(n.val, [])
                q.append(n)

            # 3. Conecta o clone do vizinho ao clone do nó atual
            curr_clone.neighbors.append(clones[n])

    # Retorna o clone da raiz
    return clones[node]
```

## 4. RESUMO DE COMPLEXIDADE

- Tempo: O(V + E) — Onde V são os Vértices (nós) e E as Arestas (conexões).  
  Visitamos cada nó e cada conexão do grafo exatamente uma vez.  
- Espaço: O(V) — O dicionário de clones e a Fila (deque) armazenam,  
  no máximo, o total de vértices do grafo.
