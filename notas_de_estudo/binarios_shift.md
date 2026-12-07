# Bitwise shift (movendo bits para os lados)

## 1. A IDEIA CENTRAL

Existem dois operadores de shift (deslocamento) que literalmente empurram os bits de um número para os lados: o Right Shift (>>) e o Left Shift (<<).  

## 2. RIGHT SHIFT (>>): EMPURRANDO PARA A DIREITA

Quando você faz `5 >> 1`, está dizendo para o computador empurrar todos os bits do número 5 uma casa para a direita.  

Número 5 em binário: 00000101  
Empurrando 1 casa:   0000010|1  -> O último '1' cai da borda e vai para o lixo.  
Como fica:           00000010   -> Que é igual a 2.  

Na prática: Fazer `>> 1` é exatamente a mesma coisa que fazer uma divisão inteira por 2. É o jeito mais rápido de dividir que o processador conhece.  

## 3. LEFT SHIFT (<<): EMPURRANDO PARA A ESQUERDA

Quando você faz `5 << 1`, empurra todos os bits uma casa para a esquerda. Isso abre um buraco na ponta direita, que o computador preenche com um zero.  

Número 5 em binário: 00000101  
Empurrando 1 casa:   00001010   -> O zero entrou no final.  
Como fica:           00001010   -> Que é igual a 10.  

Se você fizer `5 << 2` (empurrar duas casas), o número vira 20.  
Na prática: Fazer `<< 1` multiplica o número por 2. Cada vez que você empurra uma casa para a esquerda, você está dobrando o valor do número (já que cada casa vale o dobro da anterior).  

## 4. O PERIGO FÍSICO: OVERFLOW

Essa mágica de multiplicar ou dividir tem limite.  

O computador guarda esses binários em espaços de memória de 32 ou 64 bits. Se você pegar um número gigante e der um Left Shift (<<) nele, os bits vão começar a empurrar uns aos outros até que o bit da ponta esquerda caia para fora da caixa.  

Isso causa o que chamamos de Overflow. O número vai perder a integridade, e pode até invadir o primeiro bit (o de sinal), fazendo um número positivo gigante virar negativo do nada na sua tela.
