# Lista duplamente encadeada (doubly linked list)

## 1. A IDEIA BÁSICA (A ANALOGIA DA FILA)

Pense numa lista encadeada como pessoas de mãos dadas numa fila:  

- Lista Simples: Cada pessoa só segura a mão de quem está na frente ("next").  
  Você só anda para a direita (frente) e nunca consegue voltar.  
- Lista Dupla: Cada pessoa segura a mão da frente ("next") e a mão de trás ("prev").  
  Agora você pode caminhar para frente e para trás à vontade.  

As duas pontas de referência:  
- HEAD: É o primeiro da fila.  
- TAIL: É o último da fila.  

## 2. O NÓ (NODE)

O Nó é apenas a caixinha que guarda 3 informações:  
1. O valor em si (o dado).  
2. O braço da frente: "next" (quem vem depois).  
3. O braço de trás: "prev" (quem vem antes).  

Ambos os braços começam soltos (apontando para None).  

## 3. COMO MEXER NOS PONTEIROS (O PASSO A PASSO)

A) ADICIONAR NA FRENTE (add_to_front)  
- Se a lista estiver vazia:  
  O novo nó vira o HEAD e o TAIL ao mesmo tempo.  
- Se já tiver gente:  
  1. O novo nó dá a mão para o HEAD atual (novo.next = head).  
  2. O HEAD atual dá a mão para trás pro novo nó (head.prev = novo).  
  3. Você avisa a lista: "O novo nó agora é o novo HEAD".  

B) ADICIONAR NO FIM (add_to_end)  
- Se a lista estiver vazia:  
  O novo nó vira o HEAD e o TAIL ao mesmo tempo.  
- Se já tiver gente:  
  1. O novo nó dá a mão para trás pro TAIL atual (novo.prev = tail).  
  2. O TAIL atual dá a mão para a frente pro novo nó (tail.next = novo).  
  3. Você avisa a lista: "O novo nó agora é o novo TAIL".  

C) REMOVER DA FRENTE (remove_from_front)  
- Se estiver vazia: Retorna None.  
- Se só tiver 1 elemento (HEAD é igual a TAIL):  
  Zera os dois ponteiros (HEAD = None, TAIL = None) e devolve o valor.  
- Se tiver mais de um:  
  1. Guarda o valor do primeiro pra devolver no fim.  
  2. Pula a referência: o segundo elemento vira o novo HEAD (head = head.next).  
  3. Solta a mão para trás do novo HEAD (head.prev = None).  

D) REMOVER DO FIM (remove_from_end)  
- Se estiver vazia: Retorna None.  
- Se só tiver 1 elemento:  
  Zera os dois (HEAD = None, TAIL = None) e devolve o valor.  
- Se tiver mais de um:  
  1. Guarda o valor do último pra devolver no fim.  
  2. Volta a referência: o penúltimo vira o novo TAIL (tail = tail.prev).  
  3. Solta a mão para a frente desse novo TAIL (tail.next = None).  

## 4. O TRADE-OFF (POR QUE USAR?)

- O Lado Bom: Entrar e sair tanto pelo começo (HEAD) quanto pelo fim (TAIL)  
  é instantâneo: tempo constante O(1).  
- O Preço a Pagar: Gasta um pouco mais de memória do computador, já que  
  cada caixinha precisa guardar dois endereços de ponteiro (frente e trás)  
  em vez de um só.
