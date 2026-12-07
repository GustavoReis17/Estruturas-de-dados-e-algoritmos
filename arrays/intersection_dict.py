"""
LeetCode 349 · Intersection of Two Arrays (versão com dicionário)

Dadas duas listas, retorne os números que aparecem nas duas, sem repetição.
Esta versão marca os números da primeira lista num dicionário e apaga cada
um assim que o encontra na segunda, para não repetir na resposta.

Complexidade: O(n + m) tempo · O(n) espaço.
"""

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # 'seen' vai funcionar como um bloquinho de notas para a primeira lista.
        seen = {}
        # 'em_comum' é a lista vazia onde vamos guardar a resposta final.
        em_comum = []

        # Passo 1: Lemos toda a primeira lista e anotamos cada número no nosso bloquinho (dicionário).
        for n in nums1:
            seen[n] = 1

        # Passo 2: Agora vamos olhar número por número da segunda lista.
        for n in nums2:
            # O .get() verifica se esse número da lista 2 está anotado no nosso bloquinho.
            # Se estiver, significa que ele existe nas duas listas!
            if seen.get(n):
                # Como ele está nas duas listas, nós o guardamos no resultado.
                em_comum.append(n)

                # A GRANDE SACADA DO ALGORITMO:
                # Assim que achamos o número, nós o apagamos do nosso bloquinho de notas.
                # Por que? Porque se esse mesmo número aparecer de novo mais para frente na
                # lista 2, nós não vamos adicioná-lo duas vezes no resultado. Isso garante
                # que a resposta final não tenha números repetidos.
                del seen[n]

        return em_comum


testador = Solution()

print("-" * 40)

# Cenário 1: Listas com várias repetições (O mais comum)
lista1 = [1, 1, 2, 3, 3, 4, 7, 9, 12, 13, 13, 11, 13, 13]
lista2 = [4, 4, 5, 5, 6, 9, 10, 11, 12, 13, 11, 11, 11]

resultado1 = testador.intersection(lista1, lista2)
print(f"Em comum: {resultado1}\n")