"""
Pilha com array de tamanho fixo

Pilha (LIFO: o último a entrar é o primeiro a sair) com push, pop, peek e size.
A memória é reservada de uma vez (1000 posições por padrão) e um ponteiro marca
o topo. Lança IndexError ao empilhar numa pilha cheia ou desempilhar uma vazia.

Complexidade: O(1) por operação · O(max_length) espaço.
"""

class Stack:
    def __init__(self, max_length=1000):
        # Pré-aloca a memória toda de uma vez criando uma lista com 1000 zeros.
        # Isso deixa o código mais rápido porque o computador não precisa
        # procurar mais espaço na memória toda vez que você adiciona um item.
        self.items = [0] * max_length
        self.max_length = max_length

        # O ponteiro marca onde o PRÓXIMO elemento deve ser inserido.
        # Ele também diz, indiretamente, o tamanho atual da pilha.
        self.pointer = 0

    def push(self, item):
        # 1. Proteção contra Stack Overflow (Pilha Cheia)
        # Se o ponteiro chegou no limite máximo, a pilha transbordou.
        if self.pointer >= self.max_length:
            raise IndexError("Stack overflow")

        # 2. Insere o item na posição vazia atual
        self.items[self.pointer] = item

        # 3. Anda com o ponteiro um passo para frente, preparando o terreno
        # para o próximo elemento que chegar.
        self.pointer += 1

    def pop(self):
        # 1. Proteção contra remoção de pilha vazia (Stack Underflow)
        if self.pointer == 0:
            raise IndexError("Empty stack")

        # 2. Recua o ponteiro em um passo.
        # NOTA: Nós não precisamos "apagar" o valor da lista original (transformar em 0).
        # Apenas recuar o ponteiro já indica que o valor daquela casa não é mais válido
        # e será sobrescrito pelo próximo 'push'.
        self.pointer -= 1

        # 3. Retorna o item que acabou de ser "removido" da pilha.
        return self.items[self.pointer]

    def peek(self):
        # 1. Proteção igual ao pop
        if self.pointer == 0:
            raise IndexError("Empty stack")

        # 2. Retorna o elemento do topo, MAS NÃO recua o ponteiro!
        # O peek serve apenas para "espiar" o que está no topo, sem tirar de lá.
        # Como o ponteiro sempre aponta para a próxima casa vazia, o topo real é 'pointer - 1'.
        return self.items[self.pointer - 1]

    def size(self):
        # O tamanho da pilha é exatamente a posição atual do ponteiro.
        # Se o ponteiro está no índice 5, significa que temos 5 itens (do índice 0 ao 4).
        return self.pointer