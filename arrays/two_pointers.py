"""
LeetCode 557 · Reverse Words in a String III

Dada uma frase 's', inverta as letras de cada palavra, mantendo a ordem
das palavras e os espaços. Exemplo: "the sky" -> "eht yks".
Dois ponteiros marcam o início e o fim de cada palavra.

Complexidade: O(n) tempo · O(n) espaço.
"""

class Solution:
    def reverseWords(self, s):
        res = ''

        # 'l' (left) marca onde a palavra começa.
        # 'r' (right) vai andar para a direita procurando onde a palavra termina.
        l, r = 0, 0

        while r < len(s):
            # Enquanto o 'r' não bater em um espaço em branco, ele continua avançando.
            if s[r] != ' ':
                r += 1
            else:
                # Quando acha o espaço, sabemos que a palavra acabou.
                # Pegamos o pedaço da string (do 'l' ao 'r'), invertemos com [::-1]
                # e jogamos no resultado final, já colocando o espaço de volta.
                res += s[l:r][::-1] + ' '

                # O 'r' pula o espaço em branco.
                r += 1

                # O 'l' é puxado para onde o 'r' está, para começar a ler a próxima palavra.
                l = r

        # Como a última palavra da frase não tem um espaço depois dela, o loop acaba
        # e ela fica de fora. Essa linha final serve justamente para pegar essa
        # última palavra, inverter e juntar no resultado.
        res += s[l:r][::-1]

        return res


sol = Solution()
print(sol.reverseWords("ola mundo do bem sssss"))