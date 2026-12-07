"""
LeetCode 387 · First Unique Character in a String

Dada uma string 's', retorne o índice do primeiro caractere que aparece
uma única vez. Se nenhum caractere for único, retorne -1.

Complexidade: O(n) tempo · O(k) espaço, onde k é o número de caracteres diferentes.
"""

class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Dicionário que vai guardar as informações de cada letra.
        d = {}

        # O 'enumerate' é ótimo porque ele nos dá duas coisas ao mesmo tempo a cada volta do loop:
        # 'idx' = a posição (índice) da letra na palavra
        # 'ch' = a própria letra (caractere)
        for idx, ch in enumerate(s):

            # Se a letra ainda não está no nosso dicionário...
            if not d.get(ch):
                # A GRANDE SACADA: Em vez de guardar só o número de vezes que a letra apareceu,
                # nós guardamos uma pequena lista com duas informações: [posição_dela, contagem].
                # Como é a primeira vez que a vemos, a contagem é 1.
                d[ch] = [idx, 1]

            # Se a letra já existe no dicionário, nós só vamos lá na lista dela
            # e aumentamos a contagem (que está na posição 1 da listinha) em +1.
            else:
                d[ch][1] += 1

        # Agora que já contamos tudo, vamos olhar para o nosso dicionário.
        # No Python atual, o dicionário lembra exatamente a ordem em que as letras foram inseridas.
        for ch, val in d.items():

            # 'val' é aquela nossa listinha [posição, contagem].
            # Verificamos: essa letra apareceu exatamente 1 vez?
            if val[1] == 1:
                # Se sim, como o dicionário está na ordem original, esse é o primeiro
                # caractere único! Então retornamos a posição dele (que guardamos no val[0]).
                return val[0]

        # Se o loop acabar e não achar nenhuma letra que apareceu uma vez só,
        # retornamos -1 para indicar que não existe caractere único.
        return -1


testador = Solution()

print("-" * 40)
palavra1 = "leetcode"
resultado1 = testador.firstUniqChar(palavra1)
print(f"Cenário 1 ('{palavra1}'): Índice {resultado1}")

palavra2 = "loveleetcode"
resultado2 = testador.firstUniqChar(palavra2)
print(f"Cenário 2 ('{palavra2}'): Índice {resultado2}")