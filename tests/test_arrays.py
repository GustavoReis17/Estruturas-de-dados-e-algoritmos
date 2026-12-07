import random

import pytest

from arrays.binary_search import binary_search
from arrays.exponential_search import exponential_search

LISTA = [1, 3, 5, 7, 9, 11, 13]


@pytest.mark.parametrize("busca", [binary_search, exponential_search])
def test_lista_vazia_retorna_menos_um(busca):
    # Caso de borda: antes da correção, a busca exponencial quebrava com IndexError aqui
    assert busca([], 5) == -1


@pytest.mark.parametrize("busca", [binary_search, exponential_search])
@pytest.mark.parametrize("alvo, indice", [(1, 0), (7, 3), (13, 6)])
def test_acha_no_inicio_no_meio_e_no_fim(busca, alvo, indice):
    assert busca(LISTA, alvo) == indice


@pytest.mark.parametrize("busca", [binary_search, exponential_search])
@pytest.mark.parametrize("alvo", [0, 4, 14])
def test_alvo_ausente_retorna_menos_um(busca, alvo):
    # Menor que todos, entre dois números e maior que todos
    assert busca(LISTA, alvo) == -1


@pytest.mark.parametrize("busca", [binary_search, exponential_search])
def test_igual_ao_index_do_python_em_listas_aleatorias(busca):
    for _ in range(200):
        lista = sorted(set(random.randint(-50, 50) for _ in range(random.randint(1, 30))))
        alvo = random.randint(-55, 55)
        esperado = lista.index(alvo) if alvo in lista else -1
        assert busca(lista, alvo) == esperado
