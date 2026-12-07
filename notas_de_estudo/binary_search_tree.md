# Binary search tree (árvore binária de busca)

## 1. A REGRA DE OURO (A DIFERENÇA DO "SEARCH")

Uma Árvore Binária (Binary Tree) normal só tem a regra de ter no máximo 2  
filhos (esquerda e direita). Mas o que implementamos aqui é uma Binary  
SEARCH Tree (BST).  

A diferença é a regra de organização que faz a busca voar:  
- Tudo que for MENOR que o nó atual desce para a ESQUERDA.  
- Tudo que for MAIOR desce para a DIREITA.  

Isso cria um sistema de navegação natural. Cada passo que você dá descendo  
na árvore, você corta metade das possibilidades, sem precisar ler tudo.  

## 2. COMO A ESTRUTURA FUNCIONA (A BASE)

A arquitetura é dividida em duas classes:  
- TreeNode: É a peça do Lego. Em vez de ter só uma setinha apontando pra  
  frente como na Linked List, ele tem duas (self.left e self.right).  
- BinaryTree: É a gerência. A única coisa que ela segura na mão é o self.root  
  (a raiz/o topo da árvore). A partir do Root, a gente acha todo o resto.  

## 3. A LÓGICA DE INSERÇÃO (INSERT)

Todo insert começa no topo (Root):  
- Se a árvore estiver vazia (root = None), o novo número senta na cadeira  
  de Root e o trabalho acaba.  
- Se já tem Root, chamamos a função recursiva auxiliar.  

A recursão faz uma pergunta básica olhando pro nó atual:  
"O número novo é menor ou maior que você?"  
- Se for MENOR: Olhamos pro lado esquerdo. Se estiver vazio, penduramos o  
  nó lá (node.left = TreeNode). Se já tiver alguém lá, passamos a bola pra  
  ele chamando a recursão de novo.  
- Se for MAIOR: Exatamente a mesma coisa, mas descendo pela direita.  

## 4. A LÓGICA DE BUSCA (SEARCH)

A busca é a parte mais elegante do código, guiada por dois casos de parada:  
1. Nó atual é None? O caminho acabou e não achamos o número. Retorna False.  
2. Nó atual é igual ao número procurado? Bingo. Retorna True.  

Se não bateu em nenhum dos dois, o código vira uma bifurcação simples:  
- O número que eu quero é menor que o nó atual? Então eu retorno o resultado  
  da busca chamando o caminho da esquerda.  
- Se for maior, retorno o resultado da busca chamando o caminho da direita.  

## 5. RESUMO DE COMPLEXIDADE (O PONTO FRACO)

- Tempo Médio (Busca e Inserção): O(log N). Extremamente rápido.  
- Tempo Pior Caso: O(N).  
  Se você tentar inserir os números já em ordem (ex: 1, 2, 3, 4, 5), a árvore  
  vai crescer toda para a direita. Ela deixa de ser uma árvore e vira uma Linked  
  List comum na diagonal, perdendo toda a vantagem de velocidade.  
  (Na vida real, usam-se árvores auto-balanceáveis, como AVL ou Red-Black, para  
  evitar isso).
