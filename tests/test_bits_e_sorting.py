import random

from bit_manipulation.missing_number import Solution as MissingNumber
from sorting.bubble_sort import bubble
from sorting.quick_sort import quicksort


# ---------- Missing Number com XOR ----------

def test_missing_number_exemplos():
    solucao = MissingNumber()
    assert solucao.missingNumber([3, 0, 1]) == 2
    assert solucao.missingNumber([0, 1]) == 2
    assert solucao.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8


def test_missing_number_falta_o_zero():
    assert MissingNumber().missingNumber([1]) == 0


# ---------- Ordenação ----------

def test_quick_sort_ordena_igual_ao_sorted():
    for _ in range(50):
        lista = [random.randint(-100, 100) for _ in range(random.randint(0, 30))]
        esperado = sorted(lista)
        quicksort(lista, 0, len(lista) - 1)
        assert lista == esperado


def test_bubble_sort_ordena_igual_ao_sorted():
    for _ in range(20):
        lista = [random.randint(-100, 100) for _ in range(random.randint(0, 15))]
        assert bubble(list(lista)) == sorted(lista)
