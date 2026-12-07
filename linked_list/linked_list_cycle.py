"""
LeetCode 141 · Linked List Cycle

Dada a cabeça de uma lista encadeada, retorne True se ela tiver um ciclo.
Usa o algoritmo de Floyd: um ponteiro lento (tartaruga) e um rápido (lebre).
Se houver ciclo, os dois acabam se encontrando.

Complexidade: O(n) tempo · O(1) espaço.
"""

from typing import Optional


# A "caixinha" básica de uma Lista Encadeada (Linked List).
# Cada caixinha guarda um valor e uma seta apontando para a próxima (next).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Os dois ponteiros começam juntos na linha de largada (o início da lista).
        slow = head  # A tartaruga
        fast = head  # A lebre

        # O loop continua enquanto a lebre (fast) não chegar no final da pista.
        # Precisamos checar 'fast' e também o 'fast.next' para garantir que a lebre
        # consiga dar o pulo duplo de forma segura, sem dar erro de "tentar pular pro vazio".
        while fast and fast.next:

            # A tartaruga dá apenas 1 passo por vez.
            slow = slow.next

            # A lebre é mais rápida e dá 2 passos por vez.
            fast = fast.next.next

            # A LÓGICA DO CÍRCULO:
            # Se a pista for reta, a lebre vai simplesmente chegar no final e o loop acaba.
            # Mas, se a pista for um círculo (um loop infinito), a lebre nunca vai achar o fim.
            # Em vez disso, ela vai ficar dando voltas e, mais cedo ou mais tarde,
            # vai acabar alcançando a tartaruga "por trás" e esbarrando nela.
            if slow == fast:
                # Eles bateram no mesmo lugar! Isso prova que existe um círculo.
                return True

        # Se a lebre conseguiu sair do loop 'while', significa que ela encontrou o fim da lista (None).
        # Logo, a pista é uma reta, não tem círculo.
        return False