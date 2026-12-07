"""
Quick Sort

Ordena a lista no lugar. A partição (esquema de Lomuto) usa o último
elemento como pivô, joga os menores para a esquerda e os maiores para a
direita, e depois ordena cada lado recursivamente.

Complexidade: O(n log n) em média e O(n²) no pior caso (lista já ordenada)
· O(log n) espaço de recursão em média.
"""

from rich import print


# --- PASSO 1: DIVIDIR E CONQUISTAR ---
def quicksort(arr, left, right):
    # Condição de parada da recursão: se a esquerda cruzar ou igualar a direita,
    # o pedaço da lista já tem 1 elemento só, ou seja, já está ordenado.
    if left < right:
        # A função partition escolhe um pivô, joga os menores para a esquerda,
        # os maiores para a direita e nos devolve a posição final desse pivô (pi).
        pi = partition(arr, left, right)

        # Agora o pivô já está no lugar certo para sempre!
        # Recursivamente, mandamos ordenar o pedaço que ficou à esquerda dele...
        quicksort(arr, left, pi - 1)

        # ...e o pedaço que ficou à direita dele.
        quicksort(arr, pi + 1, right)


# --- PASSO 2: A MÁGICA DA PARTIÇÃO ---
def partition(arr, left, right):
    # ESCOLHA DO PIVÔ: Existem várias estratégias, aqui escolhemos o último elemento.
    # O objetivo final é colocar esse número na posição correta dele na lista.
    pivot = arr[right]

    # O ponteiro 'i' representa a fronteira dos números menores que o pivô.
    # Começa "fora" da lista (um passo antes do 'left') porque ainda não achamos ninguém.
    i = left - 1

    # O ponteiro 'j' é o explorador. Ele percorre do início até o penúltimo elemento.
    for j in range(left, right):

        # Se o explorador achar alguém que é menor ou igual ao pivô...
        if arr[j] <= pivot:
            # ...nós expandimos a nossa fronteira dos menores (i += 1)
            i += 1
            # E trocamos o elemento menor que o 'j' achou, jogando ele lá pra fronteira!
            arr[i], arr[j] = arr[j], arr[i]

    # Quando o explorador 'j' termina, sabemos que do início até 'i' só tem números menores.
    # Então, pegamos o nosso pivô (que estava lá no final em arr[right])
    # e colocamos ele EXATAMENTE logo após a fronteira (i + 1).
    arr[i + 1], arr[right] = arr[right], arr[i + 1]

    # Retornamos o índice de onde o pivô ficou, para o quicksort saber onde dividir a lista.
    return i + 1


# --- TESTE E VISUALIZAÇÃO ---
if __name__ == "__main__":
    arr = [0, 3, 2, 5, 9, 7, 1, 6, 8, 4]
    quicksort(arr, 0, len(arr) - 1)

    # Imprimindo a lista de forma direta
    print(f"\nArray Ordenado: {arr}")