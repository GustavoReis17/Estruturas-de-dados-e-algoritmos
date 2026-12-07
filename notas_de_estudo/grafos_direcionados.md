# Grafos direcionados (directed graphs)

## 1. A IDEIA CENTRAL (RUAS DE MÃO ÚNICA)

Até agora, na maioria dos exercícios, trabalhamos com grafos  
"não direcionados", onde a conexão entre dois nós é uma via de  
mão dupla.  

Em um Grafo Direcionado, as conexões têm uma DIREÇÃO específica.  
Eles são ligados por "setas" em vez de linhas retas.  
Se a seta aponta de A para B (A -> B), você pode viajar de A para B,  
mas NÃO pode voltar de B para A (a menos que exista uma segunda  
seta fazendo o caminho de volta).  

## 2. O EXEMPLO DO MUNDO REAL (FACEBOOK VS INSTAGRAM)

- Grafo Não Direcionado (Facebook): Se o João é amigo da Maria,  
  obrigatoriamente a Maria é amiga do João. A conexão é mútua.  
- Grafo Direcionado (Instagram/Twitter): O João pode seguir a  
  Beyoncé (João -> Beyoncé), mas isso não significa que a Beyoncé  
  segue o João. O caminho é de mão única!  

## 3. NOVA TERMINOLOGIA IMPORTANTE

Como as setas têm direção, as conexões de um nó são divididas em duas:  
- In-Degree (Grau de Entrada): Quantas setas APONTAM para o nó.  
  (Ex: Quantos seguidores você tem).  
- Out-Degree (Grau de Saída): Quantas setas SAEM do nó.  
  (Ex: Quantas pessoas você segue).  

* Curiosidade: No exercício "Destination City", o que o algoritmo  
  pediu foi exatamente para você encontrar a única cidade com  
  Out-Degree igual a ZERO!  

## 4. O IMPACTO NO CÓDIGO

A única grande mudança acontece na hora de montar o grafo  
(a Lista de Adjacência):  

- Num grafo normal: Para conectar A e B, nós adicionamos 'B' na lista  
  de 'A', E adicionamos 'A' na lista de 'B'.  
  grafo[A].append(B)  
  grafo[B].append(A)  

- Num grafo direcionado: Para representar A -> B, nós adicionamos  
  'B' apenas na lista de 'A'. O oposto não acontece!  
  grafo[A].append(B)  

Algoritmos clássicos como Busca em Largura (BFS), Busca em Profundidade  
(DFS) e Dijkstra funcionam perfeitamente aqui sem mudar o código. Eles  
naturalmente só vão conseguir "viajar" no sentido que as setas da sua  
Lista de Adjacência permitirem.
