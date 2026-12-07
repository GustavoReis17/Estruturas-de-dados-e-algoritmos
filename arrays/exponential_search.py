"""
Busca Exponencial

Dada uma lista ORDENADA e um alvo, retorne o índice do alvo ou -1.
O índice dobra (1, 2, 4, 8...) até passar do alvo, e depois uma busca binária
procura só dentro do último salto. Os prints mostram cada passo da busca.

Complexidade: O(log i) tempo, onde i é a posição do alvo · O(1) espaço.
"""

from rich import print


def binary_search(nums, n, lo=0, hi=None):
    # Como a busca binária agora vai receber pedaços cortados pela busca exponencial,
    # se o 'hi' não for definido na chamada da função, ele pega o tamanho total da lista.
    if hi is None:
        hi = len(nums)

    contador = 0
    print(f"--- INICIANDO BUSCA BINARIA ---")
    print(f"Buscando o alvo: {n}\n")

    # O loop continua enquanto houver espaço para procurar.
    while lo < hi:
        contador += 1

        # Calcula o meio exato do pedaço atual.
        mid = (lo + hi) // 2

        print(f"Indice Lo = {lo}")
        print(f"Indice Hi = {hi}")
        print(f"Indice Mid = {mid}")
        print("-" * 40)

        # Se achou no meio, encerra a busca.
        if nums[mid] == n:
            print(f"Contador da Busca Binária = {contador}")
            return mid

        # Se o alvo for maior, ignora tudo que está à esquerda.
        elif nums[mid] < n:
            lo = mid + 1

        # Se o alvo for menor, ignora tudo que está à direita.
        else:
            hi = mid

    # Se não achar o número em lugar nenhum.
    return -1


def exponential_search(arr, target):
    # Lista vazia: não tem onde procurar (sem esta checagem, arr[0] quebraria).
    if not arr:
        return -1

    # Verificamos logo de cara se o alvo é o primeiro item da lista.
    # Se for, já retornamos o índice 0 e encerramos.
    if arr[0] == target:
        return 0

    n = len(arr)

    # Começamos a nossa jornada a partir do índice 1.
    i = 1

    print(f"\n--- INICIANDO BUSCA EXPONENCIAL ---")
    print(f"Tamanho total da lista (N) = {n}")
    print(f"Buscando o alvo: {target}\n")

    # Enquanto o índice for menor que a lista e o número nesse índice ainda
    # for menor que o nosso alvo, nós podemos continuar avançando.
    while i < n and arr[i] < target:
        print(f"Índice atual (I) = {i} | Valor na lista = {arr[i]}")
        print(f"Como {arr[i]} é menor que {target}, dobrando o valor de I...")
        print("-" * 40)

        # O segredo da busca exponencial: dobramos o tamanho do salto (1, 2, 4, 8, 16...).
        i *= 2

    print(f"--- FIM DOS SALTOS ---")
    print(f"O Índice (I) parou em: {i}")
    print(f"Chamando a Busca Binária para fatiar o pedaço entre o índice {i // 2} e {min(i, n)}...\n")

    # Se por acaso o último salto caiu exatamente em cima do nosso alvo, retorna ele.
    if i < n and arr[i] == target:
        return i

    # Se passamos do alvo, sabemos que ele ficou no meio do caminho do último salto.
    # Então chamamos a busca binária pra procurar APENAS no espaço do último pulo:
    # O início é a metade do 'i' (i // 2), que foi de onde saltamos por último.
    # O fim é o próprio 'i'. A função min(i, n) só garante que o 'i' não ultrapasse o tamanho da lista.
    return binary_search(arr, target, i // 2, min(i, n))


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
    target = 10
    result = exponential_search(arr, target)
    print(f"O número {target} está no índice: {result}")