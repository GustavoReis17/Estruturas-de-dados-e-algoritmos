"""
LeetCode 217 · Contains Duplicate

Dada uma lista de inteiros 'nums', retorne True se algum valor aparecer
pelo menos duas vezes, e False se todos forem diferentes.

Complexidade: O(n) tempo · O(n) espaço (dicionário com os números já vistos).
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # Dicionário vazio que vai servir como nossa "memória".
        # Ele vai lembrar de todos os números que já lemos na lista.
        seen = {}

        # Vamos olhar um número por vez dentro da lista.
        for n in nums:
            # O .get() tenta buscar o número 'n' na nossa memória.
            # Se ele encontrar algo, significa que já vimos esse número antes.
            # Ou seja: achamos uma duplicata! Retornamos True (Verdadeiro).
            if seen.get(n):
                return True

            # Se o código chegou até aqui, é porque o número é novo.
            # Então, nós o guardamos no dicionário (recebendo o valor 1)
            # para lembrar dele nas próximas voltas do loop.
            seen[n] = 1

        # Se o loop terminar de olhar a lista inteira e não achar
        # nenhum repetido, retornamos False (Falso).
        return False


testador = Solution()

lista_com_duplicadas = [1, 2, 3, 1]
resultado_1 = testador.containsDuplicate(lista_com_duplicadas)
print(f"Cenário 1 (Tem repetido?): {resultado_1}")

lista_sem_duplicadas = [1, 2, 3, 4]
resultado_2 = testador.containsDuplicate(lista_sem_duplicadas)
print(f"Cenário 2 (Tem repetido?): {resultado_2}")

lista_vazia = []
resultado_3 = testador.containsDuplicate(lista_vazia)
print(f"Cenário 3 (Tem repetido?): {resultado_3}")

lista_longa = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
resultado_4 = testador.containsDuplicate(lista_longa)
print(f"Cenário 4 (Tem repetido?): {resultado_4}")