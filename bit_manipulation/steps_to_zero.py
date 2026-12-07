"""
LeetCode 1342 · Number of Steps to Reduce a Number to Zero
(Número de Passos para Reduzir um Número a Zero)

Dado um número inteiro 'num', devolva o número de passos necessários para o reduzir a zero.
Regra de cada passo:
- Se o número atual for par, você tem que o dividir por 2.
- Caso contrário (se for ímpar), você tem que lhe subtrair 1.

Há duas versões: com % e // e com operações bit a bit (& e >>).

Complexidade: O(log num) tempo · O(1) espaço.
"""


# --- SOLUÇÃO 1: Matemática Tradicional ---
class Solution:
    def numberOfSteps(self, num: int) -> int:
        # Variável para contar quantos passos demos até chegar no zero.
        steps = 0

        # O loop continua rodando enquanto o número não for zero.
        while num > 0:

            # O operador '%' pega o resto da divisão por 2.
            # Se sobrar 1 (for ímpar), o 'if' entende como Verdadeiro.
            if num % 2:
                # É ímpar, então subtraímos 1.
                num -= 1
            else:
                # Se o resto for 0, é par. Então dividimos por 2.
                # Usamos '//' para garantir que o resultado seja um número inteiro.
                num //= 2

            # Independentemente do que fizemos (subtrair ou dividir),
            # nós contamos que um passo foi dado.
            steps += 1

        return steps


# --- SOLUÇÃO 2: Manipulação de Bits (Modo Ninja) ---
class SolutionBit:
    def numberOfStepsBit(self, nums: int) -> int:
        steps = 0

        while nums > 0:

            # COMO FUNCIONA O '& 1':
            # Em binário, todo número ímpar termina em '1' e todo número par termina em '0'.
            # O '& 1' olha APENAS para esse último dígito binário.
            # Se for '1' (ímpar), ele entra no if. É bem mais rápido que fazer conta de divisão!
            if nums & 1:
                nums -= 1
            else:
                # COMO FUNCIONA O '>>= 1':
                # Isso empurra todos os bits do número uma casa para a direita.
                # Em binário, empurrar para a direita é EXATAMENTE a mesma coisa
                # que dividir por 2 (descartando o resto). Só que o processador faz isso voando!
                nums >>= 1

            steps += 1

        return steps