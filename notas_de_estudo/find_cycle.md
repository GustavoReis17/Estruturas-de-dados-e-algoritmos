# Detectar ciclos (linked list cycle detection)

O DESAFIO:  
Descobrir se uma lista encadeada tem um "loop" infinito — ou seja, se algum nó  
do caminho aponta de volta para um nó anterior, criando uma pista de corrida  
circular sem fim.  

## 1. A INTUIÇÃO: O ALGORITMO DA TARTARUGA E DA LEBRE (FLOYD'S CYCLE FINDING)

A lógica é prima-irmã da busca pelo meio da lista:  
Colocamos dois corredores na mesma pista (largando juntos no HEAD):  
- slow (Tartaruga): anda 1 passo por vez (slow = slow.next).  
- fast (Lebre): anda 2 passos por vez (fast = fast.next.next).  

Pense numa pista de corrida de atletismo circular:  
Se dois corredores largam juntos numa pista reta com linha de chegada, o mais  
rápido simplesmente cruza a faixa e vai embora (eles nunca mais se tocam).  
Mas, se a pista for CIRCULAR (um ciclo), o corredor mais rápido inevitavelmente  
vai dar uma volta completa e ALCANÇAR o mais lento por trás!  

## 2. AS CONDIÇÕES DO ALGORITMO

- TEM CICLO?  
  Se em qualquer momento durante a corrida o slow e o fast caírem exatamente  
  no mesmo nó (slow == fast), o ciclo está confirmado! Retorna True.  

- NÃO TEM CICLO?  
  Quem descobre o fim da lista é sempre o FAST (já que ele corre mais rápido).  
  Se o fast chegar em None, ou se o próximo dele (fast.next) for None, a lista  
  é finita e reta. O laço quebra e retornamos False.  

- LISTA VAZIA OU SÓ COM 1 NÓ (Sem ciclo):  
  Se head for None ou head.next for None, já sai direto retornando False.  

## 3. POR QUE NÃO USAR UM SET (CONJUNTO)?

- Ideia alternativa: Você poderia ir guardando cada nó visitado num `set()`.  
  Se tentar inserir um nó que já está no conjunto, achou o ciclo.  
- O problema: Gasta O(N) de memória extra só para guardar o histórico.  
- Solução Fast & Slow: Faz a mesma checagem gastando O(1) de espaço auxiliar,  
  sem alocar um único byte a mais de memória.  

## 4. RESUMO DE COMPLEXIDADE

- Tempo: O(N) — Se não tiver ciclo, corre até o fim. Se tiver ciclo, a lebre  
  alcança a tartaruga em no máximo uma volta após entrarem no loop.  
- Espaço: O(1) — Apenas dois ponteiros na memória.
