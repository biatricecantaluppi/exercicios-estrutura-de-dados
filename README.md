# Exercícios de Estruturas de Dados e Lógica em Python
Este repositório contém uma série de exercícios fundamentais para o estudo de algoritmos, abrangendo desde manipulação de vetores até estruturas de dados dinâmicas como Listas Encadeadas, Pilhas e Filas.

## Sumário
Maior e Menor em Vetores

Lista Encadeada Simples

Pilha (LIFO)

Fila (FIFO)

Verificador de Palíndromo

### 1. Maior e Menor em Vetores
Objetivo: Ler 10 números, armazená-los em um vetor e identificar os valores extremos.

Conceitos Chave:

Vetor (Array): Espaço sequencial de memória para armazenar dados do mesmo tipo.

Laços de Repetição (for): Utilizados para iterar sobre a coleção.

Lógica de Comparação: Inicialização de variáveis de controle com o primeiro elemento para evitar erros de escopo.

### 2. Lista Encadeada Simples
Objetivo: Implementar uma estrutura onde cada elemento aponta para o próximo.

Conteúdo:

Nó (Node): Objeto que contém o valor e a referência (next).

Alocação Dinâmica: Diferente dos vetores, a lista cresce conforme a necessidade, sem ocupar blocos contíguos de memória.

Percorrimento: Uso de ponteiros (referências) para navegar do "Head" (início) até o "Tail" (fim).

### 3. Pilha (LIFO)
Objetivo: Simular o comportamento de uma pilha com as operações push e pop.

Conceito LIFO (Last In, First Out):

Push: Adiciona ao topo.

Pop: Remove do topo.

Aplicações: Histórico de navegadores, editores de texto (desfazer) e chamadas de funções no processador.

### 4. Fila (FIFO)
Objetivo: Simular um sistema de atendimento com as operações enqueue e dequeue.

Conceito FIFO (First In, First Out):

Enqueue: Entrada pelo final da fila.

Dequeue: Saída pela frente da fila.

Destaque Técnico: Uso do collections.deque em Python para otimizar a performance de remoção no início da estrutura.

### 5. Verificador de Palíndromo
Objetivo: Utilizar uma Pilha para validar se uma palavra é igual quando lida de trás para frente.

Lógica do Algoritmo:

Cada caractere é empilhado.

Ao desempilhar, a ordem das letras é naturalmente invertida.

Compara-se a string original tratada (sem espaços e minúscula) com a versão invertida pela pilha.

Conteúdo: Manipulação de strings e aplicação prática de estruturas de dados.

### 6. Contagem de Pares
Conteúdo: Iiteração de vetores e aritmética de restos (módulo).

Lógica: O algoritmo percorre a estrutura linear e incrementa um contador sempre que n % 2 == 0.

### 7. Remoção em Lista Encadeada
Conteúdo: Manipulação de ponteiros/referências.

Lógica: Localização do nó alvo e reajuste da referência do nó anterior para apontar para o sucessor do nó excluído, mantendo a integridade da corrente.

### 8. Fila de Impressão
Conteúdo: Aplicação prática da estrutura Queue (FIFO).

Lógica: Gerenciamento de tarefas onde a prioridade é a ordem de chegada, garantindo que o primeiro documento enviado seja o primeiro a ser processado.
