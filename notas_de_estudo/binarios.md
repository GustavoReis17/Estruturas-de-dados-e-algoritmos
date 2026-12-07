# Números binários e manipulação de bits

## 1. COMO LER UM NÚMERO BINÁRIO (AS "CASAS")

Todo número inteiro no computador é uma sequência de bits (0s e 1s).  
Você lê isso da direita para a esquerda, e a regra é simples: cada casa  
vale o dobro da anterior. Elas representam as potências de 2:  

Casas:  ... 16 | 8 | 4 | 2 | 1  
Potência: ... 2^4|2^3|2^2|2^1|2^0  

Se tiver um '1' na casa, você soma aquele valor. Se tiver '0', ignora.  
Exemplo com o número 8:  
- A casa do 8 está ligada (1), e as outras desligadas (0).  
- Resultado em binário: 1000  

## 2. O PRIMEIRO BIT: POSITIVO OU NEGATIVO (SINAL)

Em números que aceitam valores negativos (signed integers), o computador  
precisa de um jeito de saber o sinal. Ele usa o primeiríssimo bit da esquerda  
(chamado de MSB - Most Significant Bit) pra isso.  

- Começa com 0: É um número positivo. Ex: 00001000 = +8  
- Começa com 1: É um número negativo. Ex: 10001000 = -8  
(Nota de rodapé: na prática os processadores usam uma regra chamada de  
"Complemento de 2" para os negativos, mas a lógica de olhar pro 1º bit  
para saber o sinal é sempre essa).  

## 3. O ÚLTIMO BIT: O TRUQUE DO PAR OU ÍMPAR

Essa é a melhor sacada visual dos binários. Você consegue saber se QUALQUER  
número é par ou ímpar só olhando para o último bit da direita (o LSB - Least  
Significant Bit, que é a casa do 1).  

Por que isso funciona?  
Porque todas as outras casas da esquerda (2, 4, 8, 16, 32...) são sempre  
números pares. A única casa capaz de transformar a soma total num número  
ímpar é a casa do 1.  

Então a regra de ouro é:  
- Termina em 1 = ÍMPAR (A casa do 1 tá somando).  
  Ex: 1 = 00000001  
  Ex: 3 = 00000011 (2 + 1)  
  Ex: 5 = 00000101 (4 + 1)  

- Termina em 0 = PAR (A casa do 1 tá fora).  
  Ex: 2 = 00000010  
  Ex: 4 = 00000100
