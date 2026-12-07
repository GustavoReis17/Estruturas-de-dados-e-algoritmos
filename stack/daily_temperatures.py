"""
LeetCode 739 · Daily Temperatures (Temperaturas Diárias)

Dada uma lista de inteiros 'temperatures' que representa as temperaturas diárias,
retorne uma lista 'answer' onde 'answer[i]' é o número de dias que você precisa
esperar após o i-ésimo dia para ter uma temperatura mais quente.

Complexidade: O(n) tempo · O(n) espaço (cada dia entra e sai da pilha uma vez só).
"""

from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # 1. Inicializa o array de resultados com zeros.
        # Isso é ótimo porque já resolve automaticamente os casos de
        # "dias que não têm um futuro mais quente" (eles continuam zero).
        results = [0] * len(temperatures)

        # 2. Nossa Pilha Monotônica.
        # Ela VAI GUARDAR ÍNDICES, e não os valores das temperaturas.
        stack = []

        # 3. Percorremos a lista pegando o índice (i) e a temperatura do dia (temp)
        for i, temp in enumerate(temperatures):

            # 4. A MÁGICA DA PILHA MONOTÔNICA:
            # Enquanto a pilha não estiver vazia E a temperatura atual for MAIOR
            # do que a temperatura do dia que está aguardando no topo da pilha...
            while stack and temperatures[stack[-1]] < temp:

                # ...significa que achamos um dia mais quente para o cara do topo!
                # Tiramos esse índice passado da pilha.
                index = stack.pop()

                # Calculamos quantos dias ele esperou (dia atual 'i' menos o dia passado 'index')
                # e salvamos a resposta direto na posição dele no array de resultados.
                results[index] = i - index

            # 5. Depois de resolver todos os dias passados que eram mais frios,
            # colocamos o dia de hoje (o índice dele) na pilha para ele aguardar
            # o seu próprio dia mais quente no futuro.
            stack.append(i)

        # 6. Retornamos a lista com os tempos de espera.
        return results


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    solucao = Solution()

    t1 = [73, 74, 75, 71, 69, 72, 76, 73]
    print(f"Teste 1: {solucao.dailyTemperatures(t1)}")
    # Esperado: [1, 1, 4, 2, 1, 1, 0, 0]

    t2 = [30, 40, 50, 60]
    print(f"Teste 2: {solucao.dailyTemperatures(t2)}")
    # Esperado: [1, 1, 1, 0]

    t3 = [30, 60, 90]
    print(f"Teste 3: {solucao.dailyTemperatures(t3)}")
    # Esperado: [1, 1, 0]