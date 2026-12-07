"""
Mapa de Frequência

Dada uma string 's', retorne um dicionário com quantas vezes cada caractere aparece.
Exemplo: "BANANA" -> {'B': 1, 'A': 3, 'N': 2}.

Complexidade: O(n) tempo · O(k) espaço, onde k é o número de caracteres diferentes.
"""

def frequency_map(s: str) -> dict:
    # Dicionário vazio onde vamos guardar a contagem de cada letra.
    freq = {}

    # Vamos olhar letra por letra dentro da palavra (s).
    for ch in s:

        # Verificamos se a letra atual já existe no nosso dicionário.
        if ch in freq:
            # Se já existir, significa que já vimos ela antes.
            # Então, nós apenas pegamos o valor atual dela e somamos +1.
            freq[ch] += 1

        else:
            # Se não existir, é a primeira vez que estamos vendo essa letra.
            # Então nós a adicionamos no dicionário com a contagem inicial de 1.
            freq[ch] = 1

    # Depois de ler todas as letras, devolvemos o dicionário pronto.
    return freq


freq = frequency_map("BANANA")
print(freq)