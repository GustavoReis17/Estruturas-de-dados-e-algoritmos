"""
Merge Sort em lista encadeada (LeetCode 148 · Sort List)

Ordena uma lista encadeada: acha o meio com ponteiros lento e rápido,
ordena as duas metades recursivamente e depois junta (merge) as duas
metades já ordenadas.

Complexidade: O(n log n) tempo · O(log n) espaço de recursão.
"""

from rich import print


# Nossa caixinha padrão da Lista Encadeada
class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# --- PASSO 1: ACHAR O MEIO (Tartaruga e Lebre) ---
def find_middle(head):
    slow = head
    # Um pequeno truque: a lebre começa um passo à frente.
    # Isso garante que, em listas de tamanho par, a tartaruga pare na
    # primeira metade, o que é essencial para conseguirmos cortar a lista no lugar certo.
    fast = head.next

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow


# --- PASSO 3: MESCLAR DUAS LISTAS ORDENADAS ---
def merge(l1, l2):
    # Padrão de Ouro em Listas Encadeadas: O "Dummy Node" (Nó Falso).
    # Criamos um nó vazio só para servir de ponto de partida. Isso nos salva de
    # ter que escrever um monte de 'if's chatos para saber quem é a primeira cabeça.
    head = Node()
    tail = head

    # Enquanto tivermos elementos nas duas listas para comparar:
    while l1 and l2:
        # Quem for menor, entra na nossa nova fila!
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next

        # A fila andou, movemos nosso apontador do final (tail)
        tail = tail.next

    # Quando uma das listas acabar, a outra ainda pode ter elementos.
    # Como já estão ordenados, é só plugar o resto inteiro de uma vez só!
    # O Python é esperto: 'l1 or l2' pega a lista que não for None (vazia).
    tail.next = l1 or l2

    # Retornamos head.next para pular aquele nosso "Dummy Node" vazio inicial.
    return head.next


# --- PASSO 2: DIVIDIR E CONQUISTAR (A Recursão) ---
def mergesort(head):
    # Caso Base: Se a lista estiver vazia ou só tiver 1 elemento,
    # ela já está ordenada! Não tem o que dividir.
    if not head or not head.next:
        return head

    # 1. Encontrar o meio da lista
    middle = find_middle(head)

    # 2. Salvar o início da segunda metade
    after_middle = middle.next

    # 3. A TESOURADA: Cortamos a seta do meio para separar a lista em duas!
    middle.next = None

    # 4. Magia da Recursão: Mandamos ordenar a metade da esquerda e a da direita.
    # O código vai se quebrando até ficarem listas de 1 elemento só.
    left = mergesort(head)
    right = mergesort(after_middle)

    # 5. Juntamos as duas metades já ordenadas e retornamos.
    sorted_list = merge(left, right)
    return sorted_list


# --- TESTES E VISUALIZAÇÃO ---
def imprimir_lista(head):
    valores = []
    atual = head
    while atual:
        valores.append(str(atual.val))
        atual = atual.next
    print(" -> ".join(valores))


# Montando a lista de trás para frente: 11 -> 4 -> 5 -> 9 -> 3 -> 1 -> 7
node_7 = Node(7)
node_1 = Node(1, next=node_7)
node_3 = Node(3, next=node_1)
node_9 = Node(9, next=node_3)
node_5 = Node(5, next=node_9)
node_4 = Node(4, next=node_5)
node_11 = Node(11, next=node_4)

print("Lista Desordenada:")
imprimir_lista(node_11)

print("\nLista Ordenada com Merge Sort:")
mylist = mergesort(node_11)
imprimir_lista(mylist)