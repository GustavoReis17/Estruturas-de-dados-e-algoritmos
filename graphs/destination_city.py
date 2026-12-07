"""
LeetCode 1436 · Destination City (Cidade de Destino)

Você recebe um array 'paths' (caminhos), onde paths[i] = [cidadeA, cidadeB]
significa que existe um caminho direto indo da cidadeA para a cidadeB.

Retorne a cidade de destino, ou seja, a cidade que NÃO tem nenhum caminho
saindo dela para outra cidade.

Complexidade: O(n) tempo · O(n) espaço (conjunto com as cidades de origem).
"""

class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        # 1. Cria um Set (Conjunto) para guardar as cidades que têm voos saindo delas.
        # Usamos Set em vez de Lista porque a busca (in) no Set é instantânea O(1).
        has_outgoing = set()

        # 2. Primeira passada: Registramos todas as cidades de origem.
        for path in paths:
            # path[0] é a cidade de onde estamos saindo (cidadeA).
            has_outgoing.add(path[0])

        # 3. Segunda passada: Procuramos a cidade de destino final.
        for path in paths:
            # path[1] é a cidade onde estamos chegando (cidadeB).
            # Se essa cidade NÃO estiver no nosso conjunto de origens,
            # significa que ninguém sai dela. Achamos o destino final!
            if not path[1] in has_outgoing:
                return path[1]


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
if __name__ == "__main__":
    solucao = Solution()

    # Cenário 1: Viagem longa e linear
    paths1 = [["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]
    resultado1 = solucao.destCity(paths1)
    print(f"Cenário 1:")
    print(f"Caminhos: {paths1}")
    print(f"Destino Final: {resultado1}")  # Esperado: "Sao Paulo"
    print("-" * 40)

    # Cenário 2: Caminhos fora de ordem no array
    paths2 = [["B", "C"], ["D", "B"], ["C", "A"]]
    resultado2 = solucao.destCity(paths2)
    print(f"Cenário 2:")
    print(f"Caminhos: {paths2}")
    print(f"Destino Final: {resultado2}")  # Esperado: "A"
    print("-" * 40)

    # Cenário 3: Apenas um caminho
    paths3 = [["A", "Z"]]
    resultado3 = solucao.destCity(paths3)
    print(f"Cenário 3:")
    print(f"Caminhos: {paths3}")
    print(f"Destino Final: {resultado3}")  # Esperado: "Z"