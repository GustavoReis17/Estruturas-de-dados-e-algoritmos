"""
Busca Binária

Dada uma lista ORDENADA 'nums' e um alvo 'n', retorne o índice do alvo,
ou -1 se ele não estiver na lista. A cada passo, metade da lista é descartada.

Complexidade: O(log n) tempo · O(1) espaço.
"""

def binary_search(nums, n):
    # A lista precisa estar ordenada para a busca binária funcionar.

    # 'lo' (low) marca o início da área de busca.
    # 'hi' (high) marca o final. Começa valendo o tamanho total da lista.
    lo = 0
    hi = len(nums)

    # O loop continua enquanto houver espaço para procurar entre o início e o fim.
    while lo < hi:

        # Calcula o índice que está bem no meio do pedaço atual da lista.
        # O int() garante que o resultado seja um número inteiro, sem vírgula.
        mid = int((lo + hi) / 2)

        # Se o número do meio for exatamente o que estamos procurando, achamos!
        if nums[mid] == n:
            return mid

        # Se o número do meio for menor que o nosso alvo, o alvo só pode estar
        # na metade da direita. Então movemos o 'lo' para a direita do meio.
        elif nums[mid] < n:
            lo = mid + 1

        # Se o número do meio for maior, o alvo está na metade da esquerda.
        # Então puxamos o 'hi' para o meio, descartando todo o lado direito.
        else:
            hi = mid

    # Se vasculhou a lista toda e não achou nada, retorna -1.
    return -1


a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
binary_search(a, 17)