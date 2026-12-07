"""
LeetCode 876 · Middle of the Linked List

Dada a cabeça de uma lista encadeada, retorne o nó do meio. Se a lista
tiver tamanho par, retorne o segundo dos dois nós do meio. Um ponteiro
anda de dois em dois enquanto o outro anda de um em um.

Complexidade: O(n) tempo · O(1) espaço.
"""

from typing import Optional


# A nossa clássica caixinha da Lista Encadeada.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: Optional['ListNode']) -> Optional['ListNode']:
        # 'ahead' (à frente) vai ser o nosso ponteiro rápido (a lebre).
        # Ele começa na mesma posição que o 'head'.
        # NOTA: Aqui você usou a própria variável 'head' como o ponteiro lento (a tartaruga).
        # Isso economiza criar uma variável extra chamada 'slow'!
        ahead = head

        # Enquanto o ponteiro rápido não chegar no fim da lista (ahead)
        # e ainda tiver espaço para dar o pulo duplo (ahead.next)...
        while ahead and ahead.next:
            # A lebre dá 2 passos por vez.
            ahead = ahead.next.next

            # A tartaruga dá apenas 1 passo por vez.
            head = head.next

        # Quando o loop 'while' acabar, significa que a lebre (ahead) chegou no final da lista.
        # Portanto, a tartaruga (head) parou exatamente no meio. Só retornar ela!
        return head


# --- FUNÇÕES AUXILIARES SÓ PARA TESTE ---

# Função para facilitar a criação de uma lista encadeada a partir de uma lista normal do Python.
def criar_lista(valores: list) -> Optional['ListNode']:
    if not valores: return None
    head = ListNode(valores[0])
    atual = head
    for val in valores[1:]:
        atual.next = ListNode(val)
        atual = atual.next
    return head


# Função para imprimir a lista de forma legível no terminal.
def imprimir_lista(head: Optional['ListNode']) -> str:
    valores = []
    atual = head
    while atual:
        valores.append(str(atual.val))
        atual = atual.next
    return " -> ".join(valores)


if __name__ == "__main__":
    solucao = Solution()

    # Teste 1: Quantidade ímpar de elementos (o meio é o 3)
    lista_impar = criar_lista([1, 2, 3, 4, 5])
    print(f"Lista Original (Ímpar): {imprimir_lista(lista_impar)}")
    meio_impar = solucao.middleNode(lista_impar)
    print(f"O meio até o fim é: {imprimir_lista(meio_impar)}\n")

    # Teste 2: Quantidade par de elementos (existem dois meios, 3 e 4.
    # O algoritmo sempre escolhe o segundo meio, que é o 4)
    lista_par = criar_lista([1, 2, 3, 4, 5, 6])
    print(f"Lista Original (Par): {imprimir_lista(lista_par)}")
    meio_par = solucao.middleNode(lista_par)
    print(f"O meio até o fim é: {imprimir_lista(meio_par)}")