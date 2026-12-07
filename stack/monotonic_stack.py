"""
LeetCode 496 · Next Greater Element I (Próximo Elemento Maior)

Você recebe dois arrays de números inteiros únicos, 'nums1' e 'nums2', onde
'nums1' é um subconjunto de 'nums2'.

Para cada número em 'nums1', encontre esse mesmo número em 'nums2' e retorne o
PRÓXIMO NÚMERO MAIOR que aparece à direita dele.

Complexidade: O(n + m) tempo · O(m) espaço (pilha monotônica sobre nums2 e um dicionário com as respostas).
"""

from typing import List

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # 1. Pilha Monotônica decrescente (guardará os números que estão
        # aguardando para encontrar alguém maior do que eles).
        stack = []

        # 2. Dicionário (Hash Map) para mapear rapidamente a resposta.
        # Formato -> {numero_que_estava_esperando: proximo_numero_maior}
        hashmap = {}

        # 3. Varremos apenas o array principal (nums2) para descobrir o
        # próximo maior de todo mundo de uma vez só.
        for num in nums2:

            # Se a pilha não estiver vazia e o número atual for MAIOR que o
            # número que está no topo da pilha...
            while stack and num > stack[-1]:

                # ...então o número atual é o "Próximo Maior" do cara do topo!
                # Tiramos ele da pilha e já salvamos a resposta dele no dicionário.
                hashmap[stack.pop()] = num

            # Depois de resolver os menores do passado, o número atual entra
            # na pilha para aguardar o seu próprio "Próximo Maior".
            stack.append(num)

        # 4. Montagem do resultado:
        # Para cada número no nums1, nós buscamos a resposta dele no dicionário.
        # O método .get(num, -1) é genial aqui: se o número encontrou um maior,
        # ele retorna esse maior. Se não encontrou (a chave não existe no dict),
        # ele retorna -1 automaticamente como padrão.
        return [hashmap.get(num, -1) for num in nums1]


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    solucao = Solution()

    n1_a, n2_a = [4, 1, 2], [1, 3, 4, 2]
    print(f"Teste 1: {solucao.nextGreaterElement(n1_a, n2_a)}")
    # Esperado: [-1, 3, -1]

    n1_b, n2_b = [2, 4], [1, 2, 3, 4]
    print(f"Teste 2: {solucao.nextGreaterElement(n1_b, n2_b)}")
    # Esperado: [3, -1]