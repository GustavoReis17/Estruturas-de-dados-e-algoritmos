# Encontrar o meio da lista (middle of linked list)

O DESAFIO:  
Achar o nó que está exatamente no meio de uma Linked List em apenas uma passada.  
Exemplo: [1] -> [2] -> [3] -> [4] -> [5]  -->  O meio é o [3].  

## 1. O QUE A MAIORIA PENSA PRIMEIRO (CONTAGEM EM 2 PASSADAS)

- Ideia:  
  1. Percorrer a lista inteira até o fim só contando quantos nós existem (ex: 5 nós).  
  2. Dividir por 2 (5 // 2 = 2).  
  3. Começar do início de novo e andar 2 passos até chegar no meio.  
- Funciona? Sim!  
- O problema: Você precisa andar na lista duas vezes completas. Se a lista  
  tiver milhões de registros ou estiver sendo lida como um fluxo contínuo  
  (stream), fazer duas viagens é desperdício.  

## 2. O JEITO ESPERTO: DOIS PONTEIROS (TARTARUGA E LEBRE / FAST & SLOW)

A sacada genial aqui é usar física básica: se dois corredores largam juntos  
e um corre com o DOBRO da velocidade do outro, no exato instante em que o  
mais rápido cruzar a linha de chegada, o mais lento estará na metade do percurso!  

Criamos dois ponteiros largando juntos no HEAD:  
- slow (Tartaruga): Anda 1 casa de cada vez (slow = slow.next).  
- fast (Lebre): Anda 2 casas de cada vez (fast = fast.next.next).  

SIMULAÇÃO NA PRÁTICA: [1] -> [2] -> [3] -> [4] -> [5]  
- Início:  
  slow tá no 1 | fast tá no 1  
- Passo 1:  
  slow anda 1 -> vai pro [2]  
  fast anda 2 -> vai pro [3]  
- Passo 2:  
  slow anda 1 -> vai pro [3]  
  fast anda 2 -> vai pro [5]  
- Fim da corrida:  
  O fast chegou no último nó (o próximo dele é None). Acabou!  
  Onde o slow parou? No [3], exatamente o meio da lista.  

## 3. A REGRA DE PARADA (EDGE CASE / CUIDADO IMPORTANTE)

O laço roda enquanto:  
- fast existir E fast.next existir.  

Por que as duas checagens?  
- Lista Ímpar [1, 2, 3, 4, 5]: O fast para no último nó (5), onde fast.next é None.  
- Lista Par [1, 2, 3, 4]: O fast pula do 3 direto pra fora da lista (None).  
  Se você tentar fazer None.next dá erro no código. Por isso checamos os dois!  

## 4. POR QUE ESSA SOLUÇÃO É A FAVORITA EM ENTREVISTAS?

- Tempo: O(N) — você só percorre a lista UMA única vez.  
- Espaço: O(1) — não gasta memória extra, apenas duas referências na mão.  
- Bônus: Essa mesma lógica de "slow e fast" é a base para detectar ciclos  
  na lista (Algoritmo de Floyd).
