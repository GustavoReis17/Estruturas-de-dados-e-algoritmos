"""
LeetCode 268 · Missing Number

Dada uma lista com n números distintos do intervalo 0..n, retorne o único
número que falta. Usa XOR: x ^ x = 0, então ao aplicar XOR em todos os
índices e em todos os valores, só sobra o número que falta.

Complexidade: O(n) tempo · O(1) espaço.
"""

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # A variável 'x' vai ser o nosso acumulador. Começamos com 0.
        x = 0

        # PASSO 1: Misturar tudo o que TEMOS.
        # Vamos passar por todos os números que estão dentro da lista
        # e aplicar o XOR neles.
        for num in nums:
            x ^= num

        # PASSO 2: Misturar tudo o que DEVERÍAMOS TER.
        # O range(len(nums) + 1) vai gerar todos os números de 0 até 'n'.
        # Vamos aplicar o XOR nesses números também contra o nosso acumulador 'x'.
        for i in range(len(nums) + 1):
            x ^= i

        # A GRANDE MÁGICA:
        # Como a ordem não importa na matemática do XOR, todos os números que 
        # apareceram no Passo 1 (na lista) vão encontrar o seu "par" no Passo 2 (no range)
        # e vão se cancelar (virar 0). 
        # O ÚNICO número que não vai encontrar par e não vai ser cancelado 
        # é justamente o número que estava faltando na lista!
        return x

# Exemplo mental rápido:
# Lista = [0, 1, 3] (Falta o 2. O tamanho da lista é 3, então o 'n' é 3)
# Passo 1 (nums): x = 0 ^ 1 ^ 3
# Passo 2 (range 0 até 3): x = (0 ^ 1 ^ 3) ^ (0 ^ 1 ^ 2 ^ 3)
# Cancelando os pares: 0 com 0, 1 com 1, 3 com 3.
# O que sobra? O 2!