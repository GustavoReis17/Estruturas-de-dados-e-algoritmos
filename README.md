<h1 align="center">🧠 Estruturas de Dados e Algoritmos em Python</h1>

<p align="center">
  Minhas implementações das estruturas de dados e dos algoritmos, cada uma com comentários explicando o raciocínio e uma nota de estudo com o resumo do conceito.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"/>
  <img src="https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge" alt="Status Concluído"/>
</p>

---

## 📚 Sobre

Estudo estruturas de dados porque elas decidem se um código roda em milissegundos ou em minutos. Para cada tema, implementei a estrutura do zero em vez de só usar a pronta do Python, resolvi problemas no estilo LeetCode e escrevi uma nota de estudo com a ideia central e a complexidade de tempo e espaço.

## 📂 Estrutura do Repositório

| Pasta | O que tem |
|-------|-----------|
| [`arrays`](arrays) | Busca binária, busca exponencial, two pointers, sliding window, mapa de frequência, detecção de duplicados e interseção de listas (com `dict` e com `set`) |
| [`strings`](strings) | Inversão de string, considerando que strings são imutáveis em Python |
| [`hash_map`](hash_map) | Um hash map implementado do zero, com array interno e tratamento de colisões |
| [`linked_list`](linked_list) | Lista duplamente encadeada, inverter lista, achar o meio, detectar ciclo e verificar palíndromo |
| [`stack`](stack) | Pilha com array e com lista encadeada, pilha de mínimo, parênteses válidos e pilha monotônica |
| [`heap`](heap) | Min-Heap representado como array |
| [`binary_tree`](binary_tree) | Percursos preorder, inorder e postorder, BFS, DFS e construção da árvore |
| [`graphs`](graphs) | Algoritmo de Dijkstra, clonagem de grafo e grafos direcionados |
| [`sorting`](sorting) | Bubble Sort, Merge Sort (em lista encadeada) e Quick Sort |
| [`bit_manipulation`](bit_manipulation) | Operações bit a bit: XOR para achar o número que falta e shift para reduzir um número a zero |
| [`notas_de_estudo`](notas_de_estudo) | 20 resumos, um por tema, com a ideia central e a complexidade |
| [`tests`](tests) | Testes automatizados com `pytest` para os destaques e para a ordenação |

## ⭐ Destaques

| Problema | Técnica | Complexidade | Arquivo |
|----------|---------|--------------|---------|
| Menor caminho em um grafo com pesos | Dijkstra com fila de prioridade (min-heap) | O((V + E) log V) | [`graphs/dijkstra.py`](graphs/dijkstra.py) |
| LeetCode 739 · Daily Temperatures | Pilha monotônica guardando índices | O(n) tempo · O(n) espaço | [`stack/daily_temperatures.py`](stack/daily_temperatures.py) |
| LeetCode 155 · Min Stack | Pilha auxiliar que guarda o mínimo atual | O(1) por operação | [`stack/min_stack.py`](stack/min_stack.py) |
| LeetCode 1436 · Destination City | Conjunto com as cidades de origem | O(n) tempo · O(n) espaço | [`graphs/destination_city.py`](graphs/destination_city.py) |
| Clonar um grafo | BFS com dicionário de nós já clonados | O(V + E) | [`graphs/clone_graph.py`](graphs/clone_graph.py) |
| Número que falta em uma sequência | XOR, sem memória extra | O(n) tempo · O(1) espaço | [`bit_manipulation/missing_number.py`](bit_manipulation/missing_number.py) |

## ▶️ Como executar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python graphs/dijkstra.py
```

## ✅ Testes

```bash
pytest
```

São 32 testes que verificam os destaques e as buscas com os exemplos dos enunciados e com casos de borda, como lista vazia nas buscas binária e exponencial, nó inalcançável no Dijkstra, grafo vazio no Clone Graph e mínimo repetido na Min Stack. A ordenação e as buscas também são comparadas com o `sorted()` e o `index()` do Python em listas aleatórias.

Cada arquivo começa com o enunciado do problema e a complexidade de tempo e espaço da solução.

## 🛠️ Ferramentas Utilizadas

* **Linguagem:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
* **Controle de Versão:** ![Git](https://img.shields.io/badge/Git-F05033?style=flat-square&logo=git&logoColor=white)
* **IDE:** ![PyCharm](https://img.shields.io/badge/PyCharm-000000?style=flat-square&logo=pycharm&logoColor=white)

---

### 🧑‍💻 Autor

Feito por **[Gustavo Reis](https://github.com/GustavoReis17)** · [LinkedIn](https://www.linkedin.com/in/gustavo-reis-2b2694270/)
