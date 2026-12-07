# Inverter uma linked list (reverse linked list)

O DESAFIO:  
Pegar uma lista como (1) -> (2) -> (3) e transformar em (3) -> (2) -> (1).  

Existem pelo menos 3 formas de pensar nesse problema, indo da ideia mais  
básica até a solução profissional que o mercado espera:  

## 1. A IDEIA DO "CASO DESESPERADO" (FORÇA BRUTA)

- O que é: Percorrer a lista inteira até o final, pegar o último cara (3),  
  colocar numa lista nova e apagar ele da lista antiga. Depois faz tudo de  
  novo para achar o 2, e depois para o 1.  
- Por que funciona: É intuitivo, resolve listas bem pequenas.  
- O problema: É extremamente lento (O(N^2)). Você fica indo e voltando  
  na lista várias vezes sem necessidade. Em uma lista grande, trava o sistema.  

## 2. A IDEIA DA NOVA LISTA (INSERINDO NA FRENTE)

- O que é: Criar uma lista do zero. Você lê a lista original do começo pro fim  
  (1, depois 2, depois 3). Só que, na lista nova, você sempre insere o elemento  
  NA FRENTE (no head).  
  - Pega o 1: Nova lista fica [1]  
  - Pega o 2 e bota na frente: [2] -> [1]  
  - Pega o 3 e bota na frente: [3] -> [2] -> [1]  
- Vantagem: É rápida de tempo (O(N)) e muito fácil de entender.  
- Trade-off: Gasta memória extra (O(N)), porque você duplicou todos os nós.  
  Útil se você não puder alterar a lista original.  

## 3. A SOLUÇÃO PROFISSIONAL: INVERTER OS PONTEIROS NA PRÓPRIA LISTA (IN-PLACE)

Em vez de gastar memória criando nós novos, a gente só gira as setinhas  
dos nós que já existem usando 3 ponteiros de apoio:  

- prev: Começa vazio (None) — vai ser o "novo fim" da lista.  
- curr: Começa no HEAD atual (onde estamos mexendo agora).  
- next_node: O ajudante que segura o resto da fila pra gente não perder.  

O ciclo a cada passo (enquanto existir curr):  
1. Segura o próximo: next_node = curr.next  
   (Guarda a referência pra não perder o resto da lista quando quebrar o elo)  
2. Inverte a seta: curr.next = prev  
   (O nó atual agora aponta pra trás!)  
3. Anda com o prev: prev = curr  
   (O nó que acabamos de virar agora vira o nó anterior)  
4. Anda com o curr: curr = next_node  
   (Avançamos para o próximo nó que estava guardado)  

Quando o curr chegar no None, a lista acabou e o novo HEAD será o "prev".  

- Vantagem: Tempo O(N) e gasta ZERO memória extra (O(1)).
