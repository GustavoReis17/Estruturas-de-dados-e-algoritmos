# Bubble sort (ordenação por bolha)

## 1. A INTUIÇÃO (POR QUE O NOME "BOLHA"?)

Pense em bolhas de ar subindo na água: a bolha mais pesada/maior sempre  
sobe mais rápido até a superfície.  

No array acontece a mesma coisa:  
Você compara pares de vizinhos lado a lado (esquerda e direita). Se o da  
esquerda for maior que o da direita, você inverte a posição deles.  
No fim da primeira passada, com certeza absoluta o MAIOR elemento do array  
terá "flutuado" até a última posição.  

Exemplo clássico: [5, 4, 3, 2, 1]  
- Passada 1: O 5 vai empurrando todo mundo até o final -> [4, 3, 2, 1, 5]  
- Passada 2: O 4 agora vai até o penúltimo lugar       -> [3, 2, 1, 4, 5]  
- Passada 3: O 3 vai até a antepenúltima posição      -> [2, 1, 3, 4, 5]  
- E assim sucessivamente até estar 100% ordenado.  

## 2. COMO FUNCIONA A IMPLEMENTAÇÃO (2 LAÇOS FOR)

- For de Fora (Rodadas):  
  Controla quantas passadas completas faremos no array. Roda N vezes.  

- For de Dentro (Comparação de Vizinhos):  
  Percorre o array comparando se arr[j] > arr[j + 1]. Se for, faz o swap (troca).  

- O DETALHE DO FINAL (TAMANHO - 1 - i):  
  Como a cada rodada o maior número já fica garantido no final, você não  
  precisa conferir os últimos números de novo. Então o laço de dentro vai  
  encurtando a cada passada: vai até len(arr) - 1 - i.  

## 3. O PULO DO GATO: FLAG DE OTIMIZAÇÃO (SWAPPED)

Se o array já vier quase ou totalmente ordenado (ex: [1, 2, 3, 5, 4]),  
não faz sentido rodar todos os loops até o final.  

- Colocamos uma flag: trocou = False no início de cada passada externa.  
- Se o for de dentro fizer pelo menos UMA troca, marcamos trocou = True.  
- Se o for de dentro rodar inteiro e nenhuma troca acontecer, significa que  
  a lista JÁ está perfeitamente ordenada! Damos um "break" e saímos na hora.  
  Com isso, no melhor caso ele roda em O(N).  

## 4. VANTAGENS E DESVANTAGENS (TRADE-OFFS)

- Vantagens:  
  1. Muito fácil de entender e codificar.  
  2. In-place: Espaço O(1), não aloca nenhuma estrutura extra de memória.  
  3. Estável: Não altera a ordem relativa de elementos com valores iguais.  

- Desvantagens:  
  1. Lento demais no caso médio e pior caso: O(N^2).  
  2. Faz trocas em excesso na memória, o que na vida real com arrays grandes  
     é péssimo para performance comparado a Merge Sort ou Quicksort.  

## 5. RESUMO DE COMPLEXIDADE

- Tempo (Pior Caso - lista invertida): O(N^2)  
- Tempo (Melhor Caso - com flag otimizada): O(N)  
- Espaço: O(1) auxiliar
