"""
LeetCode 234 · Palindrome Linked List

Dada a cabeça de uma lista encadeada, retorne True se os valores formarem
um palíndromo (iguais lidos de frente para trás e de trás para frente).
Esta versão copia os valores para uma lista e compara com a lista invertida.

Complexidade: O(n) tempo · O(n) espaço.
"""

from typing import Optional

# Nossa velha conhecida caixinha da Lista Encadeada.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: Optional['ListNode']) -> bool:
        # Criamos uma lista normal do Python para nos ajudar.
        # O problema da Lista Encadeada é que não conseguimos olhar para trás.
        # Então, vamos copiar os valores dela para essa lista comum.
        arr = []

        # Percorremos a Lista Encadeada do começo ao fim.
        while head is not None:
            # Guardamos o valor do nó atual na nossa lista normal.
            arr.append(head.val)
            # Andamos para o próximo nó.
            head = head.next

        # A MÁGICA DO PYTHON:
        # A sintaxe 'arr[::-1]' cria uma cópia da lista totalmente invertida.
        # Então, nós simplesmente comparamos: a lista original é igual à lista invertida?
        # Se for, retorna True (é um palíndromo). Se não, retorna False.
        return arr == arr[::-1]


# --- FUNÇÕES AUXILIARES PARA TESTE ---
def criar_lista(valores: list) -> Optional['ListNode']:
    if not valores: return None
    head = ListNode(valores[0])
    atual = head
    for val in valores[1:]:
        atual.next = ListNode(val)
        atual = atual.next
    return head

if __name__ == "__main__":
    solucao = Solution()

    # Teste 1: É igual de frente pra trás e de trás pra frente.
    lista_valida = criar_lista([1, 2, 2, 1])
    print("Teste 1 [1, 2, 2, 1]:", solucao.isPalindrome(lista_valida)) # Retorna True

    # Teste 2: O 3 quebra o padrão.
    lista_invalida = criar_lista([1, 2, 3, 1])
    print("Teste 2 [1, 2, 3, 1]:", solucao.isPalindrome(lista_invalida)) # Retorna False