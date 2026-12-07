# Merge sort (em linked lists)

## 1. A IDEIA CENTRAL

O Merge Sort brilha muito com Linked Lists. Diferente de arrays, onde o Quick Sort costuma ser o favorito, na Linked List o Merge Sort é uma das melhores opções. O motivo é simples: ele não precisa acessar posições aleatórias (índices). Ele só precisa ir andando pra frente, que é exatamente como a Linked List funciona.  

O algoritmo roda em duas etapas cravadas: Dividir e Juntar (Merge).  

## 2. ETAPA 1: DIVIDIR ATÉ NÃO DAR MAIS (mergesort e findMiddle)

A missão aqui é quebrar a lista no meio repetidamente até sobrarem apenas nós isolados.  

Como achamos o meio da lista sem saber o tamanho dela? Usando o truque dos ponteiros Slow e Fast (Tartaruga e Lebre):  
- O 'slow' anda uma casa e o 'fast' anda duas.  
- Quando o 'fast' chegar no fim da lista, o 'slow' vai estar exatamente no meio.  

O truque principal acontece agora: a gente QUEBRA a conexão.  
Pegamos a referência logo após o 'slow' (que será o início da metade da direita) e definimos `slow.next = None`. Pronto, separamos em duas listas menores. Fazemos isso recursivamente até cada lista ter só 1 nó.  

## 3. ETAPA 2: JUNTAR EM ORDEM (mergeTwoLists)

Agora que temos um monte de nós separados, começamos a costurar tudo de volta, já na ordem certa.  

Para não nos perdermos com o ponteiro inicial, criamos um "nó falso" (dummy node). Colocamos um ponteiro `tail` nele e começamos a comparar os valores da lista da esquerda (l1) com os da direita (l2):  

- O l1 é menor que o l2? Se sim, o `tail.next` aponta pro l1, e a gente avança o l1.  
- Se não, aponta pro l2, e a gente avança o l2.  
- Em seguida, avançamos o `tail` para a próxima casa.  

No final desse processo, uma das listas vai acabar primeiro. Como as duas já vêm ordenadas das chamadas anteriores, basta pegar a lista que sobrou inteira e plugar no final do `tail` (usando `tail.next = l1 or l2`).  

## 4. RESUMO DE COMPLEXIDADE

- Tempo: O(N log N). É cravado, tanto no melhor quanto no pior caso. Ele sempre quebra as listas pela metade (log N) e depois percorre os N elementos juntando tudo.  
- Espaço: O(log N). Não precisamos criar nós novos
