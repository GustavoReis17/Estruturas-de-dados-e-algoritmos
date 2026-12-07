# Quick sort (dividir para conquistar)

## 1. A IDEIA CENTRAL (DIVIDIR PARA CONQUISTAR)

O Quick Sort funciona escolhendo um elemento de referência chamado PIVÔ (PIVOT).  

A missão principal não é ordenar o array inteiro de uma vez, mas sim colocar  
esse PIVÔ no seu lugar definitivo:  
- Todos os números menores ou iguais a ele vão para a ESQUERDA.  
- Todos os números maiores vão para a DIREITA.  

Assim que o pivô encontra o seu lugar exato, ele nunca mais precisa sair dali!  
A partir disso, aplicamos essa mesma lógica recursivamente na fatia da esquerda  
e na fatia da direita, até o array todo estar em ordem.  

## 2. COMO FUNCIONA O PARTICIONAMENTO (ESQUEMA DE LOMUTO)

Na implementação que escolhe o ÚLTIMO elemento como pivô (arr[high]), usamos  
dois índices dentro do intervalo [low, high]:  

- O ponteiro i (A fronteira dos menores):  
  Começa antes do início: i = low - 1.  
  Ele marca a linha divisória de onde terminam os números que já confirmamos  
  que são menores que o pivô.  

- O ponteiro j (O explorador):  
  Percorre da esquerda até a penúltima posição (range(low, high)).  
  Ele olha elemento por elemento: "Você é menor ou igual ao pivô?"  
  - SE FOR (arr[j] <= pivot):  
    Avançamos a fronteira (i += 1) e trocamos arr[i] com arr[j].  
    Isso joga o número menor para o lado esquerdo da linha divisória.  
  - SE NÃO FOR:  
    Não faz nada com o i, só continua andando com o j.  

- O FINAL DA PARTIÇÃO (COLOCANDO O PIVÔ NO LUGAR):  
  Depois que o j olhou todo mundo, sabemos exatamente onde o pivô tem que sentar:  
  na casa logo após a fronteira (i + 1).  
  Fazemos a troca final: arr[i + 1] com arr[high] (onde o pivô estava guardado).  
  Retornamos i + 1, que é o índice exato onde o pivô se instalou.  

## 3. A RECURSÃO (DIVISÃO EM SUB-PROBLEMAS)

Com o pivô fixo no índice pi (partition index):  
1. Chamamos quicksort para o lado esquerdo: de low até pi - 1.  
2. Chamamos quicksort para o lado direito: de pi + 1 até high.  
3. Critério de parada (caso base): quando a fatia tiver 0 ou 1 elemento  
   (ou seja, quando low >= high).  

## 4. O CALCANHAR DE AQUILES: A ESCOLHA DO PIVÔ

A performance do Quick Sort depende diretamente do pivô escolhido:  

- Caso Médio / Melhor Caso (O(N log N)):  
  Acontece quando o pivô escolhido divide o array em duas partes equilibradas.  
  O algoritmo voa, sendo um dos mais rápidos do mundo para ordenação em memória.  

- Pior Caso (O(N^2)):  
  Acontece se o pivô escolhido for sempre o menor ou sempre o maior elemento  
  do array (exemplo: rodar o código escolhendo o último elemento em um array  
  que JÁ está ordenado ou invertido).  
  Nesse caso, a árvore de divisão degenera em uma linha reta, como se fosse  
  um Bubble Sort.  

## 5. RESUMO DE COMPLEXIDADE

- Tempo Médio: O(N log N)  
- Tempo Pior Caso: O(N^2)  
- Espaço Auxiliar: O(log N) — devido à pilha de chamadas da recursão (in-place).  
}
