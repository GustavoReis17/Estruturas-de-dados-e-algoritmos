"""
Pilha com lista encadeada

Pilha (LIFO) com push, pop, peek e size, onde o topo é o primeiro nó da lista.
Diferente da versão com array, não tem limite de tamanho.

Complexidade: O(1) por operação · O(n) espaço.
"""

# Nossa clássica "caixinha" da Lista Encadeada
class Node:
    def __init__(self, value=None):
        self.value = value
        # O 'next' aqui sempre vai apontar para o elemento que está ABAIXO dele na pilha
        self.next = None


class Stack:
    def __init__(self):
        # A pilha começa vazia, então não temos um topo
        self.top = None
        # Mantemos um contador de tamanho para que o método size() seja O(1).
        # Se não fizéssemos isso, teríamos que percorrer todos os 'next' para contar.
        self._size = 0

    def push(self, item):
        # 1. Cria a nova caixinha (o novo prato que vai pro topo)
        new_node = Node(item)

        # 2. O 'next' desse novo topo aponta para o antigo topo (que agora fica embaixo dele)
        new_node.next = self.top

        # 3. Atualizamos a referência da pilha: o topo oficial agora é a nossa nova caixinha
        self.top = new_node

        # 4. Aumentamos o tamanho da pilha
        self._size += 1

    def pop(self):
        # 1. Proteção: não dá para tirar algo de uma pilha vazia
        if self.top is None:
            raise IndexError("empty stack")

        # 2. Guardamos o nó atual do topo em uma variável temporária
        poped_node = self.top

        # 3. O novo topo passa a ser o elemento que estava logo abaixo dele
        self.top = poped_node.next

        # 4. Diminuímos o tamanho da pilha
        self._size -= 1

        # 5. Devolvemos apenas o VALOR do nó que removemos (e não o objeto Node inteiro)
        return poped_node.value

    def peek(self):
        # Proteção igual ao pop
        if self.top is None:
            raise IndexError("empty stack")

        # Retornamos o valor do topo, mas sem mexer nos ponteiros!
        return self.top.value

    def size(self):
        # Retorno instantâneo graças ao nosso contador interno
        return self._size


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)

print(stack.pop())  # Output: 3 (Removeu o topo)
print(stack.peek())  # Output: 2 (Apenas olhou o novo topo)
print(stack.size())  # Output: 2 (Ficaram 2 elementos)

# Esvaziando o resto da pilha
print(stack.pop())  # Output: 2
print(stack.pop())  # Output: 1

# O próximo pop vai disparar a nossa proteção (IndexError: empty stack),
# pois a pilha já está totalmente vazia!
# print(stack.pop())
# print(stack.pop())