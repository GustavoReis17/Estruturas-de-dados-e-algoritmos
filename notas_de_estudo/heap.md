# Heap (min-heap e max-heap)

## 1. A IDEIA CENTRAL E A "ORDENAÇÃO FRACA"

O Heap é uma Árvore Binária focada em PRIORIDADE. Ele possui uma  
"ordenação fraca" (fraca na horizontal, forte na vertical): não  
importa se o filho da esquerda é maior ou menor que o da direita.  
A única garantia absoluta é a relação entre Pai e Filho.  

## 2. A REGRA DE OURO (PROPRIEDADE DO HEAP)

- Min-Heap: Qualquer nó Pai é sempre MENOR (ou igual) aos seus  
  filhos. O menor elemento absoluto sempre estará no topo (raiz).  
- Max-Heap: Qualquer nó Pai é sempre MAIOR (ou igual) aos seus  
  filhos. O maior elemento absoluto sempre estará no topo.  

## 3. A MAGIA DO ARRAY (COMO É ARMAZENADO)

Apesar de ser conceitualmente uma árvore, nós NÃO usamos objetos  
com ponteiros (como nas Linked Lists). Armazenamos tudo de forma  
linear em um Array (Lista).  

Nós navegamos por essa "árvore imaginária" usando matemática pura.  
Se você está em um nó de índice 'N' no array:  
- Filho da Esquerda: (2 * N) + 1  
- Filho da Direita:  (2 * N) + 2  
- Pai:               (N - 1) // 2  

## 4. INSERÇÃO E REMOÇÃO (O REBALANCEAMENTO)

Como a árvore precisa manter a regra de ouro, qualquer alteração  
exige uma reordenação (Heapify):  

- REMOVER O TOPO (Pop): Você tira a raiz e a árvore fica sem topo.  
  Para arrumar, você pega o ÚLTIMO elemento do array, coloca no  
  topo, e faz ele "afundar" (Heapify Down), trocando de lugar com  
  seus filhos até a regra voltar a valer.  

- ADICIONAR ELEMENTO (Push): Você insere o número no final do array.  
  Se ele for menor que o pai dele, você faz ele "flutuar" (Heapify Up),  
  trocando de lugar com o pai até encontrar a posição certa.
