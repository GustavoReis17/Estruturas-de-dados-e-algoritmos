# Pilhas (stacks)

## 1. A IDEIA CENTRAL (O PRÍNCIPIO LIFO)

Uma Pilha (Stack) é uma estrutura de dados linear que segue  
rigorosamente a regra LIFO: Last In, First Out (O último a entrar é  
o primeiro a sair).  

A melhor analogia do mundo real é uma pilha de pratos: você coloca  
um prato limpo no topo da pilha. Quando alguém precisa de um prato,  
sempre pega o que está no topo. O primeiro prato que foi colocado lá  
na base será o último a ser usado.  

## 2. ONDE ISSO É USADO NA PRÁTICA?

- Botão "Voltar" do navegador: Empilha as abas que você visita e  
  desempilha quando você quer voltar.  
- Função Desfazer (Ctrl+Z): Cada ação sua é colocada no topo da pilha.  
  Ao dar Ctrl+Z, o programa dá um "pop" e desfaz a última ação.  
- Call Stack do Computador: É assim que a memória gerencia funções  
  dentro de outras funções (é a base de como a Recursão funciona).  

## 3. AS TRÊS OPERAÇÕES PRINCIPAIS

- PUSH: Adiciona um novo elemento no topo da pilha.  
- POP: Remove e devolve o elemento que está no topo da pilha.  
- PEEK (ou TOP): Apenas "espia" quem está no topo, retornando seu  
  valor, mas sem retirá-lo de lá.  

* Regra de Ouro: Em uma pilha pura, você NUNCA pode acessar, alterar  
  ou buscar elementos do meio ou do fundo diretamente. Você é cego para  
  tudo, exceto para o topo.  

## 4. IMPLEMENTAÇÃO NO PYTHON

Apesar de termos implementado "na mão" controlando um ponteiro para fins  
didáticos, no dia a dia do Python usamos uma simples Lista para isso:  

stack = []  
stack.append(10)  # Equivalente ao PUSH (O(1))  
stack.pop()       # Equivalente ao POP (O(1))  
topo = stack[-1]  # Equivalente ao PEEK (O(1))  

## 5. RESUMO DE COMPLEXIDADE

- Tempo: O(1) — Como nós sempre manipulamos apenas o topo  
  (através de um ponteiro ou do final de uma lista), não precisamos  
  deslocar nenhum outro elemento na memória. Push, Pop e Peek  
  são operações instantâneas.  
- Espaço: O(N) — No pior dos casos, a estrutura ocupará espaço  
  proporcional à quantidade máxima de elementos inseridos nela.
