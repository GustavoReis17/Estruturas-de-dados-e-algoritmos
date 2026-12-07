# Lista é palíndromo? (palindrome linked list)

O DESAFIO:  
Saber se a lista encadeada é lida da mesma forma de frente pra trás  
e de trás pra frente.  
Exemplo: [1] -> [2] -> [2] -> [1]  (É palíndromo!)  
Exemplo: [1] -> [2] -> [3]        (Não é palíndromo!)  

## 1. O CAMINHO SIMPLES E SEGURO: JOGAR NUM ARRAY (LISTA DO PYTHON)

Como uma lista encadeada não deixa a gente andar pra trás facilmente, a  
solução mais intuitiva é transformar os dados num Array comum:  

- Como fazer:  
  1. Cria uma lista vazia: valores = []  
  2. Percorre a lista encadeada do início ao fim usando head = head.next  
  3. A cada nó, faz valores.append(head.val)  
  4. No final, compara se a lista é igual a ela invertida:  
     valores == valores[::-1]  

- Por que é ótima:  
  Fácil de codar, rápida de implementar na vida real e tem risco quase zero  
  de você se perder em ponteiros ou gerar loops acidentais.  
- O Trade-off:  
  Gasta memória O(N), porque você duplicou todos os elementos dentro do array.  

## 2. O CAMINHO DE ENGENHARIA AVANÇADA: O(1) DE ESPAÇO (SEM MEMÓRIA EXTRA)

Para resolver sem gastar memória extra, a gente combina dois algoritmos  
que já aprendemos antes:  

Passo 1: Achar o Meio  
- Usa ponteiros slow e fast (lebre e tartaruga).  
- Quando o fast chegar ao fim, o slow parou exatamente no meio da lista.  

Passo 2: Inverter a Segunda Metade  
- Pega a partir do meio e INVERTE os ponteiros da segunda metade  
  (usando o Reverse in-place clássico: prev, curr, next_node).  
- A lista [1 -> 2 -> 2 -> 1] vira:  
  Primeira metade: [1] -> [2]  
  Segunda metade:  [1] -> [2]  (agora invertida apontando pro meio)  

Passo 3: Comparação Ponta a Ponta  
- Coloca um ponteiro no começo da lista original (p1) e outro ponteiro  
  no começo da metade invertida (p2).  
- Vai andando passo a passo com os dois:  
  - Se todos os valores baterem: Retorna True (é palíndromo!).  
  - Se algum for diferente: Retorna False.  

*(Opcional de boa prática: desinverter a lista no final para deixá-la  
como estava antes de devolver o resultado).*  

## 3. QUAL ESCOLHER NA PRÁTICA?

- Em Projetos Reais (Produção):  
  A Solução 1 (Array) costuma ser muito melhor. O código fica legível em  
  3 linhas, sem perigo de quebrar referências ou causar problemas de concorrência.  
- Em Entrevistas Técnicas:  
  Você explica a Solução 1 primeiro para mostrar velocidade e raciocínio prático,  
  e depois diz: "Se a restrição do sistema for economizar memória ao extremo,  
  posso fazer in-place com slow/fast e reverse em O(1) de espaço". Isso ganha a sala.  

## 4. RESUMO DE COMPLEXIDADE

- Solução 1 (Array):  
  Tempo: O(N) | Espaço: O(N)  
- Solução 2 (Two Pointers + Reverse):  
  Tempo: O(N) | Espaço: O(1)
