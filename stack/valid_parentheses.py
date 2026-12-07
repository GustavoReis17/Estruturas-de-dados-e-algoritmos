"""
LeetCode 20 · Valid Parentheses (Parênteses Válidos)

Dada uma string 's' contendo apenas os caracteres '(', ')', '{', '}', '[' e ']',
determine se a string de entrada é válida.

Complexidade: O(n) tempo · O(n) espaço (a pilha guarda os símbolos ainda abertos).
"""

class Solution:
    def isValid(self, s: str) -> bool:
        # 1. Nossa Pilha (Stack) que vai guardar APENAS os caracteres de abertura.
        stack = []

        # 2. O Dicionário de "Matches".
        # A sacada aqui é colocar quem FECHA como chave e quem ABRE como valor.
        # Assim, quando acharmos um fechamento, sabemos instantaneamente quem deve estar na pilha.
        mapping = {")":"(", "]": "[", "}": "{" }

        # 3. Percorremos a string caractere por caractere
        for char in s:

            # Se o caractere for um FECHAMENTO (ou seja, se ele é uma chave no nosso mapping):
            if char in mapping:

                # Verificamos duas coisas:
                # - 'stack' verifica se a pilha NÃO está vazia (não podemos fechar o que nem abrimos).
                # - 'stack[-1] == mapping[char]' verifica se o topo da pilha (o último que abriu)
                #   é exatamente o par correto do caractere de fechamento atual.
                if stack and stack[-1] == mapping[char]:
                    # Deu "Match"! Tudo certo. Removemos o caractere de abertura do topo da pilha.
                    stack.pop()

                else:
                    # Se a pilha estiver vazia OU o parêntese do topo for de um tipo diferente,
                    # a string é inválida. Já podemos parar o código aqui.
                    return False

            # Se o caractere NÃO for um fechamento, significa que ele é uma ABERTURA.
            else:
                # Aberturas simplesmente vão direto para o topo da pilha aguardando o seu par.
                stack.append(char)

        # No final, se a string for perfeita, não pode sobrar ninguém na pilha (todas as
        # aberturas encontraram seus fechamentos).
        # 'not len(stack)' vai retornar True se a pilha estiver vazia (tamanho 0 = Falso -> not Falso = True).
        # E vai retornar False se sobrar algo (tamanho > 0 = Verdadeiro -> not Verdadeiro = False).
        return not len(stack)


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    solucao = Solution()

    print(f"Teste 1 ('()'): {solucao.isValid('()')}")           # Esperado: True
    print(f"Teste 2 ('()[]{{}}'): {solucao.isValid('()[]{}')}") # Esperado: True
    print(f"Teste 3 ('(]'): {solucao.isValid('(]')}")           # Esperado: False
    print(f"Teste 4 ('([)]'): {solucao.isValid('([)]')}")       # Esperado: False (Ordem errada)
    print(f"Teste 5 ('{{[]}}'): {solucao.isValid('{[]}')}")     # Esperado: True
    print(f"Teste 6 (']'): {solucao.isValid(']')}")             # Esperado: False (Fechamento sem abertura)
    print(f"Teste 7 ('['): {solucao.isValid('[')}")             # Esperado: False (Abertura sem fechamento)