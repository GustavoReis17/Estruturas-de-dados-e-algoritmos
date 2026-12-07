"""
LeetCode 206 · Reverse Linked List

Dada a cabeça de uma lista encadeada, inverta a lista e retorne a nova cabeça.
A inversão é feita no lugar, virando o ponteiro 'next' de cada nó.

Complexidade: O(n) tempo · O(1) espaço.
"""

from typing import Optional


# A nossa clássica "caixinha" da Lista Encadeada.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional['ListNode']) -> Optional['ListNode']:
        # 'new_list' vai ser a cabeça da nossa nova lista invertida.
        # Ela começa como None (vazia) porque o primeiro elemento da lista original
        # vai acabar se tornando o ÚLTIMO elemento da lista invertida (que deve apontar para None).
        new_list = None

        # O 'head' vai ser o nosso ponteiro atual.
        # O loop continua enquanto tivermos caixinhas para processar.
        while head:
            # PASSO 1: Salvar o resto da lista.
            # Como vamos cortar a seta do nó atual, precisamos guardar quem é
            # o próximo da fila, senão perdemos o resto da lista inteira!
            next_node = head.next

            # PASSO 2: A mágica acontece (Inverter a seta).
            # Pegamos a seta da caixinha atual (head.next) e apontamos ela para trás,
            # ou seja, para a nossa lista invertida que estamos construindo.
            head.next = new_list

            # PASSO 3: Atualizar a cabeça da lista nova.
            # Agora que a caixinha atual já está apontando para trás, ela se torna
            # o novo início da nossa lista invertida.
            new_list = head

            # PASSO 4: Andar para frente.
            # Pegamos aquele resto de lista que salvamos no Passo 1 e definimos
            # como o novo 'head' para a próxima rodada do loop.
            head = next_node

        # No final, o 'head' vai ser None e o 'new_list' estará apontando
        # exatamente para o último nó da lista original (que agora é o primeiro!).
        return new_list


# --- FUNÇÕES DE TESTE E VISUALIZAÇÃO ---

# Função auxiliar para imprimir a lista de um jeito bonito no terminal
def imprimir_lista(head: Optional['ListNode']):
    valores = []
    atual = head
    while atual:
        valores.append(str(atual.val))
        atual = atual.next
    print(" -> ".join(valores))


if __name__ == "__main__":
    # Criando os nós de trás pra frente para amarrar um no outro
    no5 = ListNode(5)
    no4 = ListNode(4, next=no5)
    no3 = ListNode(3, next=no4)
    no2 = ListNode(2, next=no3)
    head_original = ListNode(1, next=no2)

    print("Lista Original:")
    imprimir_lista(head_original)  # Vai imprimir: 1 -> 2 -> 3 -> 4 -> 5

    solucao = Solution()
    head_invertida = solucao.reverseList(head_original)

    print("\nLista Invertida:")
    imprimir_lista(head_invertida)  # Vai imprimir: 5 -> 4 -> 3 -> 2 -> 1