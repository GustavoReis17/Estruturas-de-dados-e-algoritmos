"""
LeetCode 3090 · Maximum Length Substring With At Most Two Occurrences

Dada uma string 's', retorne o tamanho da maior substring em que cada
caractere aparece NO MÁXIMO DUAS vezes. A janela cresce pela direita e,
quando uma letra chega a 3 ocorrências, encolhe pela esquerda.

Complexidade: O(n) tempo · O(k) espaço, onde k é o número de caracteres diferentes.
"""

class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        # Proteção inicial: se a palavra for vazia, não tem o que procurar.
        if len(s) == 0:
            return 0

        # 'l' (left/esquerda) e 'r' (right/direita) são as bordas da nossa janela.
        # Ambos começam no índice 0 (primeira letra).
        l, r = 0, 0

        # '_max' vai guardar o nosso recorde de maior tamanho encontrado.
        # Começa valendo 1, porque se a string não é vazia, no mínimo tamanho 1 ela tem.
        _max = 1

        # Dicionário para contar quantas vezes cada letra aparece dentro da nossa janela.
        # Já registramos a primeira letra que está na posição inicial.
        contador = {}
        contador[s[0]] = 1

        # O loop continua enquanto o ponteiro da direita não chegar no final da palavra.
        while r < len(s) - 1:
            # Expandimos nossa janela dando um passo para a direita.
            r += 1

            # Contamos a letra nova que acabou de entrar na janela.
            if contador.get(s[r]):
                contador[s[r]] += 1
            else:
                contador[s[r]] = 1

            # A REGRA: Nenhuma letra pode aparecer mais de 2 vezes.
            # Se a letra que acabou de entrar fez o contador bater 3, a janela ficou inválida.
            # O que fazemos? Puxamos a borda da esquerda ('l') para frente para encolher
            # a janela e ir "jogando fora" as letras até o problema se resolver.
            while contador[s[r]] == 3:
                contador[s[l]] -= 1
                l += 1

            # Depois que a janela está válida de novo, calculamos o tamanho dela.
            # A fórmula (r - l + 1) dá exatamente o tamanho da janela atual.
            # A função max() compara o tamanho atual com o nosso recorde (_max) e guarda o maior.
            _max = max(_max, r - l + 1)

        return _max


sol = Solution()
print(sol.maximumLengthSubstring("eceba"))
print(sol.maximumLengthSubstring("abbbac"))
print(sol.maximumLengthSubstring("aaaaa"))