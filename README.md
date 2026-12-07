<h1 align="center">🧠 Estruturas de Dados e Algoritmos em Python</h1>

<p align="center">
  Minhas implementações das estruturas de dados e dos algoritmos que mais aparecem em entrevistas técnicas, cada uma com comentários explicando o raciocínio e uma nota de estudo com o resumo do conceito.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"/>
  <img src="https://img.shields.io/badge/Status-Em_Andamento-yellow?style=for-the-badge" alt="Status Em Andamento"/>
</p>

---

## 📚 Sobre

Estudo estruturas de dados porque elas decidem se um código roda em milissegundos ou em minutos. Para cada tema, implementei a estrutura do zero em vez de só usar a pronta do Python, resolvi problemas no estilo LeetCode e escrevi uma nota de estudo com a ideia central e a complexidade de tempo e espaço.

## 📂 Estrutura do Repositório

| Pasta | O que tem |
|-------|-----------|
| [`Arrays`](Arrays) | Busca binária, busca exponencial, two pointers, sliding window, mapa de frequência e detecção de duplicados com hash |
| [`Strings`](Strings) | Inversão de string, considerando que strings são imutáveis em Python |
| [`Hash Map`](Hash%20Map) | Um hash map implementado do zero, com array interno e tratamento de colisões |
| [`Linked List`](Linked%20List) | Lista duplamente encadeada, inverter lista, achar o meio, detectar ciclo e verificar palíndromo |
| [`Stack`](Stack) | Pilha com array e com lista encadeada, pilha de mínimo, parênteses válidos e pilha monotônica |
| [`Heap`](Heap) | Min-Heap representado como array |
| [`Binary Tree`](Binary%20Tree) | Percursos preorder, inorder e postorder, BFS, DFS e construção da árvore |
| [`Grafos`](Grafos) | Algoritmo de Dijkstra, clonagem de grafo e grafos direcionados |
| [`Sorting`](Sorting) | Bubble Sort, Merge Sort (em lista encadeada) e Quick Sort |
| [`Binários`](Bin%C3%A1rios) | Operações bit a bit com XOR para achar o número que falta |
| [`Notas de estudo`](Notas%20de%20estudo) | 22 resumos, um por tema, com a ideia central e a complexidade |

## ⭐ Destaques

| Problema | Técnica | Arquivo |
|----------|---------|---------|
| Menor caminho em um grafo com pesos | Dijkstra com fila de prioridade (min-heap) | [`Grafos/Dijkstra.py`](Grafos/Dijkstra.py) |
| LeetCode 739 · Daily Temperatures | Pilha monotônica guardando índices | [`Stack/DailyTemperatures.py`](Stack/DailyTemperatures.py) |
| LeetCode 155 · Min Stack | Pilha auxiliar que guarda o mínimo atual | [`Stack/Stack_min.py`](Stack/Stack_min.py) |
| LeetCode 1436 · Destination City | Grafo direcionado com conjunto de origens | [`Grafos/Grafos Direcionados.py`](Grafos/Grafos%20Direcionados.py) |
| Clonar um grafo | BFS com dicionário de nós já visitados | [`Grafos/Clone_Graph.py`](Grafos/Clone_Graph.py) |
| Número que falta em uma sequência | XOR, sem memória extra | [`Binários/Numero_em_falta.py`](Bin%C3%A1rios/Numero_em_falta.py) |

## ▶️ Como executar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install rich
python "Grafos/Dijkstra.py"
```

A maioria dos arquivos traz exemplos de teste no final e roda sozinha.

## 🛠️ Ferramentas Utilizadas

* **Linguagem:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
* **Controle de Versão:** ![Git](https://img.shields.io/badge/Git-F05033?style=flat-square&logo=git&logoColor=white)
* **IDE:** ![PyCharm](https://img.shields.io/badge/PyCharm-000000?style=flat-square&logo=pycharm&logoColor=white)

---

### 🧑‍💻 Autor

Feito por **[Gustavo Reis](https://github.com/GustavoReis17)** · [LinkedIn](https://www.linkedin.com/in/gustavo-reis-2b2694270/)
