"""
LeetCode 155 · Min Stack (Pilha Mínima)

Projete uma pilha que suporte as operações de push (empilhar), pop (desempilhar),
top (espiar o topo) e que consiga recuperar o menor elemento da pilha em tempo constante.

Complexidade: O(1) por operação · O(n) espaço (uma pilha auxiliar guarda o mínimo de cada momento).
"""

class MinStack:
    def __init__(self):
        # Pilha principal que guarda os valores reais inseridos.
        self.stack = []

        # Pilha auxiliar (o pulo do gato!).
        # Ela vai guardar o "histórico" de qual era o menor valor da pilha
        # no momento exato em que cada elemento entrou.
        self.minStack = []

    def push(self, val: int) -> None:
        # Sempre adicionamos o valor real na pilha principal.
        self.stack.append(val)

        # Lógica do Mínimo: Se a minStack já tem algo, comparamos o valor atual
        # com o menor valor que tínhamos até agora (que está no topo da minStack).
        # A variável 'val' passa a guardar o "vencedor" dessa disputa.
        if self.minStack:
            val = min(self.minStack[-1], val)

        # Empilhamos o vencedor na minStack. Assim, as duas pilhas
        # crescem juntas e ficam sempre sincronizadas!
        self.minStack.append(val)

    def pop(self) -> None:
        # Quando removemos o topo da pilha principal, também removemos o
        # topo da minStack. Isso "desfaz" o histórico, voltando o mínimo
        # para o estado anterior perfeitamente.
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        # Retorna o último elemento da pilha principal (O(1)).
        return self.stack[-1]

    def getMin(self) -> int:
        # O grande momento! Como a nossa minStack sempre tem o menor valor
        # correspondente no seu topo, buscar o mínimo custa tempo O(1) imediato.
        return self.minStack[-1]


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    minStack = MinStack()
    minStack.push(-2)
    minStack.push(0)
    minStack.push(-3)

    print(f"Mínimo atual: {minStack.getMin()}")  # Esperado: -3

    print("Fazendo pop()...")
    minStack.pop()

    print(f"Topo atual: {minStack.top()}")       # Esperado: 0
    print(f"Mínimo atual: {minStack.getMin()}")  # Esperado: -2