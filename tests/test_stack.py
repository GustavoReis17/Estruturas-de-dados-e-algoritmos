from stack.daily_temperatures import Solution as DailyTemperatures
from stack.min_stack import MinStack


# ---------- Daily Temperatures (LeetCode 739) ----------

def test_daily_temperatures_exemplos():
    solucao = DailyTemperatures()
    assert solucao.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert solucao.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert solucao.dailyTemperatures([30, 60, 90]) == [1, 1, 0]


def test_daily_temperatures_sempre_esfriando():
    # Nenhum dia mais quente no futuro: todos esperam 0
    assert DailyTemperatures().dailyTemperatures([90, 80, 70]) == [0, 0, 0]


def test_daily_temperatures_um_dia():
    assert DailyTemperatures().dailyTemperatures([50]) == [0]


# ---------- Min Stack (LeetCode 155) ----------

def test_min_stack_exemplo_do_enunciado():
    pilha = MinStack()
    pilha.push(-2)
    pilha.push(0)
    pilha.push(-3)
    assert pilha.getMin() == -3
    pilha.pop()
    assert pilha.top() == 0
    assert pilha.getMin() == -2


def test_min_stack_com_minimo_repetido():
    pilha = MinStack()
    for valor in (2, 1, 1):
        pilha.push(valor)
    pilha.pop()
    # Ainda sobrou um 1 na pilha, então o mínimo continua 1
    assert pilha.getMin() == 1
