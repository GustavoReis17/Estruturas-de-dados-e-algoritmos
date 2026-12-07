"""
LeetCode 349 · Intersection of Two Arrays (versão com set)

Dadas duas listas, retorne os números que aparecem nas duas, sem repetição.
Esta versão converte as listas em conjuntos e usa a interseção (&).
A ordem do resultado não é garantida.

Complexidade: O(n + m) tempo · O(n + m) espaço.
"""

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # A função set() converte a lista em um "conjunto".
        # A principal mágica do set é que ele não aceita valores repetidos.
        # Então, se nums1 for [1, 1, 2], set1 vira apenas {1, 2}.
        set1 = set(nums1)

        # Fazemos a mesma limpeza de repetições com a segunda lista.
        set2 = set(nums2)

        # O símbolo comercial '&' faz uma "intersecção".
        # Ele olha para os dois sets e cria um novo separando APENAS
        # os números que existem em ambos ao mesmo tempo.
        # Por fim, o list() pega esse resultado e transforma de volta em uma lista normal.
        return list(set1 & set2)


testador = Solution()
print("-" * 40)

# Cenário 1: Listas com várias repetições (O mais comum)
lista1 = [1, 1, 2, 3, 3, 4, 7, 9, 12, 13, 13, 11, 13, 13]
lista2 = [4, 4, 5, 5, 6, 9, 10, 11, 12, 13, 11, 11, 11]

resultado1 = testador.intersection(lista1, lista2)
print(f"Em comum: {resultado1}\n")