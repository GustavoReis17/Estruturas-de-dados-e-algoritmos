# Algoritmo de dijkstra - o menor caminho

## 1. A IDEIA CENTRAL (O GPS DA COMPUTAÇÃO)

O algoritmo de Dijkstra serve para encontrar o menor caminho  
(shortest path) de um ponto de partida (nó inicial) para todos  
os outros pontos em um grafo onde as conexões têm "pesos"  
(como distância em km, tempo em minutos, pedágio, etc).  

## 2. COMO FUNCIONA: AS 3 FERRAMENTAS

Para o algoritmo não andar em círculos e não calcular coisas  
repetidas, ele usa três estruturas:  

A) Tabela de Distâncias e Caminhos:  
Exatamente como você desenhou!  
Guarda: [Vértice] | [Menor Distância do Início] | [Vértice Anterior]  
No início, a distância do ponto de partida é 0, e a de todos os  
outros é Infinito (∞).  

B) Lista de Abertos (Fila de Prioridade / Min-Heap):  
Guarda os nós que nós já "enxergamos", mas ainda não exploramos.  
Sempre escolhemos o nó dessa lista que tem a MENOR distância atual.  

C) Lista de Visitados (Set):  
Nós que já exploramos totalmente. Se um nó está aqui, a distância  
dele já é a menor possível e está "trancada". Nunca mais voltamos nele.  

## 3. O PASSO A PASSO

1. Começamos no nó 'A' (distância 0).  
2. Tiramos o 'A' dos Abertos e colocamos nos Visitados.  
3. Olhamos todos os vizinhos de 'A'.  
4. A MÁGICA: Para cada vizinho, calculamos:  
   (Distância até chegar aqui + Peso da aresta até o vizinho).  
   Se esse valor for MENOR do que a distância que o vizinho tem  
   atualmente na Tabela, nós ATUALIZAMOS a Tabela dele (nova distância  
   e marcamos o 'A' como Vértice Anterior).  
5. Pegamos o próximo nó da lista de Abertos (sempre o que tiver a  
   menor distância) e repetimos o processo até a lista de Abertos esvaziar.  

## 4. RESUMO DE COMPLEXIDADE (Correção Importante)

- Tempo: O((V + E) * log V) -> Onde V são os Vértices e E as Arestas.  
  Apesar de visitarmos cada nó apenas uma vez, nós gastamos tempo  
  para encontrar qual é o nó com a menor distância na Lista de Abertos.  
  Se usarmos uma estrutura inteligente chamada Min-Heap, esse tempo é log V.  
  (Se usarmos uma lista normal, o tempo piora para O(V²)).  

- Espaço: O(V) -> Precisamos de espaço para guardar a Tabela de distâncias,  
  a Lista de Visitados e a Lista de Abertos. Todas têm, no máximo,  
  o tamanho do número de Vértices do grafo.
