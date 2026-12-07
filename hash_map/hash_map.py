"""
Hash Map implementado do zero

Estrutura chave-valor com put, get e remove. A função hash escolhe um dos
"baldes" (buckets), e as colisões são resolvidas guardando vários pares
no mesmo balde (encadeamento separado).

Complexidade: O(1) por operação em média · O(n) no pior caso,
quando muitas chaves caem no mesmo balde.
"""

class HashMap:
    def __init__(self, size=100) -> None:
        # Define o tamanho inicial do nosso array principal.
        self.size = size

        # Cria uma lista de "baldes" (buckets).
        # Cada balde é uma lista vazia. Isso é crucial para resolver COLISÕES:
        # se duas chaves caírem no mesmo índice, ambas viverão na lista daquele índice.
        self.buckets = [[] for _ in range(size)]

    def hash(self, key):
        # 1. Usa a função nativa hash() do Python para transformar a chave em um número inteiro.
        # 2. Usa o operador módulo (%) para garantir que esse número caiba dentro
        #    do limite do nosso array (de 0 até self.size - 1).
        return hash(key) % self.size

    def put(self, key, value):
        # Descobre em qual índice (balde) essa chave deve morar.
        index = self.hash(key)
        bucket = self.buckets[index]

        # Verifica se a chave JÁ EXISTE dentro deste balde.
        # Usamos enumerate para saber a posição exata (i) caso precisemos atualizar.
        for i, (k, v) in enumerate(bucket):
            if k == key:
                # Se a chave já existe, nós apenas ATUALIZAMOS o valor dela e encerramos.
                bucket[i] = (key, value)
                return

        # Se o loop terminar e não achar a chave, adicionamos uma nova tupla (chave, valor).
        bucket.append((key, value))

    def get(self, key):
        # Descobre o índice da chave. A mágica do Hash Map é que essa busca pelo
        # índice é instantânea O(1).
        index = self.hash(key)
        bucket = self.buckets[index]

        # Como pode haver mais de um item no mesmo balde (colisão),
        # procuramos exatamente a chave que queremos.
        for k, v in bucket:
            if k == key:
                return v

        # Se varreu o balde e não achou, a chave não existe.
        return None

    def remove(self, key):
        # Descobre o índice e isola o balde.
        index = self.hash(key)
        bucket = self.buckets[index]

        # Procura a chave dentro do balde.
        for i, (k, v) in enumerate(bucket):
            if k == key:
                # Se achou, deleta o item da lista (usando o índice 'i' do enumerate).
                del bucket[i]
                return

    def __str__(self):
        # Método especial para imprimir o HashMap de forma bonita.
        # Ele varre todos os baldes, ignora os vazios, e converte as tuplas em dicionários
        # apenas para facilitar a visualização no print.
        return str([{k: v for k, v in bucket} for bucket in self.buckets if bucket])


# ==========================================
# CÓDIGO DE TESTE
# ==========================================
hash_map = HashMap()

# Inserindo dados de tipos diferentes (String e Inteiro como chave)
hash_map.put("augusto", 30)
hash_map.put("matheus", 25)
hash_map.put(17, ("cachorro", 13))

# Mostra o estado interno dos baldes que têm algum conteúdo
print(hash_map)

# Busca um valor específico (Output: 30)
print(hash_map.get("augusto"))

# Remove a chave
hash_map.remove("augusto")

# Tenta buscar a chave removida (Output: None)
print(hash_map.get("augusto"))