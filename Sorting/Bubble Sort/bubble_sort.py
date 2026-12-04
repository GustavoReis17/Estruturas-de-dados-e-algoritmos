from rich import print


def bubble(nums):
    size = len(nums)  # Corrigido de sizu para size

    for k in range(size):
        print(f"Passada {k}: {nums}")

        for i in range(size - 1):
            if nums[i] > nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]

    return nums


print("\nResultado Final:", bubble([5, 4, 3, 2, 1]))
from rich import print


def bubble(nums):
    size = len(nums)

    # O loop de fora (k) dita quantas "passadas" vamos dar na lista.
    # No pior dos casos (como a sua lista que está totalmente invertida),
    # precisamos dar uma passada para cada elemento.
    for k in range(size):
        print(f"Passada {k}: {nums}")

        # O loop de dentro (i) é quem realmente faz o trabalho pesado.
        # Ele vai até o penúltimo elemento (size - 1) porque nós sempre
        # comparamos o atual (i) com o próximo (i + 1). Se fôssemos até o final,
        # o (i + 1) tentaria acessar um vizinho que não existe e daria erro.
        for i in range(size - 1):

            # Se o número da esquerda for maior que o vizinho da direita, eles estão fora de ordem!
            if nums[i] > nums[i + 1]:
                # A MÁGICA DO PYTHON:
                # Nós trocamos os dois de lugar simultaneamente.
                # Em linguagens antigas (como C ou Java), você precisaria criar uma
                # variável temporária (temp) para não perder o valor. O Python faz direto!
                nums[i], nums[i + 1] = nums[i + 1], nums[i]

    return nums


print("\nResultado Final:", bubble([5, 4, 3, 2, 1]))