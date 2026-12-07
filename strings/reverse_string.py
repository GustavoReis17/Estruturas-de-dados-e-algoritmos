"""
LeetCode 917 · Reverse Only Letters

Dada uma string 's', inverta APENAS as letras: números, espaços e símbolos
continuam na mesma posição. Exemplo: "a-bC-dEf" -> "f-Ed-Cba".
Como strings são imutáveis em Python, o texto vira lista para trocar as letras.

Complexidade: O(n) tempo · O(n) espaço.
"""

from rich import print


class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        # Em Python, strings são "imutáveis" (não dá para trocar uma letra no meio dela).
        # Então, o primeiro passo é converter a string em uma lista de caracteres.
        # Dica: 'list(s)' faria exatamente a mesma coisa de forma um pouco mais direta.
        arr = [ch for ch in s]

        # Inicializamos os nossos Dois Ponteiros.
        # 'left' começa na primeira letra (esquerda).
        # 'right' começa na última letra (direita).
        left = 0
        right = len(arr) - 1

        # O loop continua até os ponteiros se encontrarem no meio da palavra.
        while left < right:

            # CASO 1: Os dois ponteiros estão olhando para LETRAS.
            # É aqui que a mágica acontece! Nós trocamos as duas de lugar.
            if arr[left].isalpha() and arr[right].isalpha():
                arr[left], arr[right] = arr[right], arr[left]
                # Como já trocamos, andamos com os dois ponteiros para a próxima posição.
                left += 1
                right -= 1

            # CASO 2: O da direita é letra, mas o da esquerda é um SÍMBOLO.
            # O símbolo tem que ficar parado, então nós apenas andamos com o ponteiro
            # da esquerda para a frente, tentando achar uma letra na próxima rodada.
            elif arr[right].isalpha():
                left += 1

            # CASO 3: O da esquerda é letra, mas o da direita é um SÍMBOLO.
            # Mesma lógica: andamos com o ponteiro da direita para trás para tentar achar uma letra.
            elif arr[left].isalpha():
                right -= 1

            # CASO 4: Os dois são SÍMBOLOS.
            # Nenhum dos dois pode ser movido de lugar, então só andamos com
            # os dois ponteiros para procurar letras nas próximas posições.
            else:
                left += 1
                right -= 1

        # Por fim, colamos a nossa lista de volta em uma string única.
        return "".join(arr)


testador = Solution()

print("-" * 40)

# Cenário 1: Letras misturadas com um único símbolo
texto1 = "ab-cd"
resultado1 = testador.reverseOnlyLetters(texto1)
print(f"Cenário 1: '{texto1}' -> '{resultado1}'")
# Esperado: 'dc-ba'

# Cenário 2: Muitos símbolos e números (O verdadeiro teste de estresse)
texto2 = "a-bC-dEf-ghIj"
resultado2 = testador.reverseOnlyLetters(texto2)
print(f"Cenário 2: '{texto2}' -> '{resultado2}'")
# Esperado: 'j-Ih-gfe-dCbA'
print("-" * 40)