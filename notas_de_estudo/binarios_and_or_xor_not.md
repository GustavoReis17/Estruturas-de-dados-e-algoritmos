# Operadores bitwise (and, or, xor, not)

## 1. AND (&) - OS DOIS PRECISAM SER VERDADEIROS

O AND compara bit a bit. O resultado só é '1' se AMBOS os bits forem '1'.  
Se tiver pelo menos um '0', o resultado é '0'.  

Exemplo 1: 101 & 101 = 101 (Todos bateram)  
Exemplo 2: 101 & 010 = 000 (Nenhum '1' e '1' alinhado)  

Três regras de ouro do AND:  
- (N) & 0000 = 0. Qualquer coisa com zero zera tudo.  
- (N) & 1111 = N. Qualquer coisa com 1111 devolve ela mesma.  
- (N) & 0001 = Testa paridade. Como ele zera as outras casas e só olha a casa do 1 (o LSB), se a resposta for 1, o número é Ímpar. Se for 0, é Par.  

## 2. OR (|) - PELO MENOS UM PRECISA SER VERDADEIRO

O OR também compara bit a bit. Mas aqui, se tiver UM ÚNICO '1' na coluna, o resultado desce como '1'.  

Exemplo: 101 | 010 = 111  
A primeira casa tinha um 1, a segunda tinha um 1, e a terceira também. Então todas acenderam no resultado.  

## 3. XOR (^) - OS OPOSTOS SE ATRAEM

XOR significa "Ou Exclusivo". A regra dele é: se os bits forem DIFERENTES (um '1' e o outro '0'), ele retorna '1'. Se forem IGUAIS (dois '1' ou dois '0'), ele retorna '0'.  

Exemplo 1: 101 ^ 110 = 011  
Exemplo 2: 110 ^ 100 = 010  

Duas regras de ouro do XOR:  
- (N) ^ (N) = 0. Todo número XOR ele mesmo dá zero! Antigamente os programadores de C e Assembly usavam isso pra zerar variáveis bem rápido na memória sem precisar jogar o valor 0 lá dentro.  
- (N) ^ 0 = N. Fazer XOR com zero devolve o próprio número, sem alterar nada.  

## 4. NOT (~) - O INVERSOR ESPELHADO

O NOT é o mais simples e direto de todos, só que ele trabalha sozinho (não compara dois números). Ele pega os bits de UM número e inverte tudo: onde tem 1 vira 0, onde tem 0 vira 1.  

Exemplo visual:  
Número 5:  0000 0101  
Fazendo ~5: 1111 1010  

O detalhe chato: Nas linguagens modernas (como Python, C, Java), os inteiros têm sinal positivo e negativo controlados por aquele primeiro bit (MSB). Como o NOT inverte tudo, ele acaba invertendo o sinal também!  
Então se você fizer ~5 num console de Python, não vai ver o número solto, a linguagem vai te devolver um -6 por causa da forma como o processador lida com negativos (o Complemento de 2).  

Resumo prático do NOT: Ele é um interruptor geral que apaga todas as luzes que estão acesas e acende todas que estão apagadas de uma vez só.
