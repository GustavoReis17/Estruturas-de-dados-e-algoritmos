"""
Lista Duplamente Encadeada

Cada nó aponta para o próximo (next) e para o anterior (prev), e a lista
guarda o primeiro (head) e o último (tail). Permite inserir e remover
tanto no início quanto no fim.

Complexidade: O(1) para cada inserção ou remoção nas pontas.
"""

# A caixinha da Lista Duplamente Encadeada.
# Agora ela conhece quem está na frente (next) e quem está atrás (prev).
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


# Corrigi o nome só para ficar certinho: DoublyLinkedList (Lista Duplamente Encadeada)
class DoublyLinkedList:
    def __init__(self):
        # A lista precisa saber onde começa (head) e onde termina (tail).
        # No começo, ela nasce totalmente vazia.
        self.head = None
        self.tail = None

    # --- ADICIONAR NO INÍCIO ---
    def add_to_front(self, value):
        new_node = Node(value)

        # Como ele vai entrar na frente de todos, a seta 'next' dele
        # tem que apontar para quem é o atual primeiro da lista (o antigo head).
        new_node.next = self.head

        # Se já existia alguém na lista (self.head não é None)...
        if self.head:
            # Pegamos o antigo primeiro e dizemos: "agora tem alguém atrás de você".
            self.head.prev = new_node
        else:
            # Se a lista estava vazia, esse novo nó é o primeiro e também o ÚLTIMO.
            self.tail = new_node

        # Por fim, oficializamos que o novo nó é o novo início da lista.
        self.head = new_node

    # --- ADICIONAR NO FINAL ---
    def add_to_end(self, value):
        new_node = Node(value)

        # Como vai entrar no final, ele olha para trás (prev) e aponta para o atual último (tail).
        new_node.prev = self.tail

        # Se já existia alguém no fim da lista...
        if self.tail:
            # O antigo último passa a apontar para frente, conectando no novo nó.
            self.tail.next = new_node
        else:
            # Se a lista estava vazia, esse novo nó é o último, mas também o PRIMEIRO.
            self.head = new_node

        # Oficializamos que a cauda (tail) agora é esse novo nó.
        self.tail = new_node

    # --- REMOVER DO INÍCIO ---
    def remove_from_front(self):
        # Se a lista já estiver vazia, não tem o que remover.
        if not self.head:
            return None

        # Guardamos o valor para poder devolver ele no final da função.
        removed_value = self.head.value

        # O novo início (head) passa a ser o segundo elemento da lista.
        self.head = self.head.next

        # Se a lista ainda tiver alguém (não esvaziou totalmente)...
        if self.head:
            # Cortamos a seta que apontava para trás (para o nó que acabou de ser removido).
            self.head.prev = None
        else:
            # Se o head ficou None, significa que tiramos o último elemento que sobrava.
            # Então a cauda (tail) também tem que ser None.
            self.tail = None

        return removed_value

    # --- REMOVER DO FINAL ---
    def remove_from_end(self):
        # Se a lista estiver vazia, não tem o que remover.
        if not self.tail:
            return None

        removed_value = self.tail.value

        # O novo final (tail) passa a ser o penúltimo elemento.
        self.tail = self.tail.prev

        # Se a lista ainda tiver alguém...
        if self.tail:
            # Cortamos a seta que apontava para o cara que acabamos de remover.
            self.tail.next = None
        else:
            # Se a lista ficou vazia, ajustamos o head para None também.
            self.head = None

        return removed_value