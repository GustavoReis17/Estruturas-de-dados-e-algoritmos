# Hash maps (tabelas hash / dicionários)

## 1. A IDEIA CENTRAL (O "CÓDIGO DE TRAPAÇA")

O Hash Map (Dicionário em Python) é uma estrutura de dados baseada em  
pares de Chave-Valor (Key-Value). Ele é considerado o "código de trapaça"  
das entrevistas porque transforma buscas que levariam tempo O(N) em  
consultas instantâneas O(1).  

## 2. O EXEMPLO DO MUNDO REAL

Pense num guarda-volumes. Você entrega sua mochila (Valor) e recebe uma  
pulseira com um número (Chave). Quando você quer a mochila de volta, você  
não precisa abrir e olhar todos os armários um por um. Você olha o número,  
vai direto no armário exato e pega suas coisas.  

## 3. A MÁGICA: COMO FUNCIONA POR DEBAIXO DOS PANOS?

Apesar de parecer complexo, um Hash Map é essencialmente um Array (Lista)  
turbinado por uma Função Hash.  
- A Função Hash atua como um tradutor matemático: ela pega a sua chave  
  (ex: a string "augusto") e a converte em um número inteiro (ex: índice 42).  
- Você então guarda o seu valor na posição 42 desse array.  
- Na hora de buscar "augusto", a função hash recalcula e cospe 42 novamente,  
  permitindo que o código acesse o índice 42 instantaneamente.  

## 4. O PROBLEMA DAS COLISÕES (SEPARATE CHAINING)

Como a memória tem limite, às vezes a função hash traduz chaves diferentes  
para o mesmo número (ex: "augusto" e "joao" caem no índice 42). Isso é uma Colisão.  
- A Solução: Usamos "Baldes" (Buckets). Em vez de guardar o valor direto na  
  posição 42, nós criamos uma Lista lá dentro. Se der colisão, nós apenas  
  adicionamos "joao" na mesma listinha de "augusto". Na hora da busca, o  
  computador vai direto no 42 e faz uma varredura minúscula só nessa lista.  

## 5. RESUMO DE COMPLEXIDADE

- Tempo (Busca, Inserção, Remoção): O(1) na média.  
  *Nota: No pior caso teórico absoluto (se todas as chaves do mundo colidirem  
  no mesmo balde), a busca cai para O(N), mas o Python redimensiona a tabela  
  automaticamente para garantir que isso não aconteça.*  
- Espaço: O(N). A estrutura ocupa memória proporcional aos itens armazenados.  

## 6. NO PYTHON DO DIA A DIA

Nós nunca implementamos as funções hash e os baldes manualmente em produção.  
Usamos a sintaxe nativa super otimizada do Python:  

mapa = {}                   # Cria o HashMap  
mapa["augusto"] = 30        # put() instantâneo  
valor = mapa["augusto"]     # get() instantâneo  
del mapa["augusto"]         # remove() instantâneo  
if "augusto" in mapa:       # verificação O(1) instantânea
