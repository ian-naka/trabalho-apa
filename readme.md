# Trabalho Análise e Projeto de Algoritmos

## Integrantes
  - Felipe Lima Nogueira - 202335006
  - Ian Nakamura Okano Preste - 202335038
  - Igor Rocha Matos - 202335041

## Reducao de 3-SAT para Conjunto Dominante

Cada variável vira um triângulo com os vertices do literal positivo, do
literal negativo e um auxiliar. Cada cláusula vira um vértice ligado aos três literais que aparecem nela. O limite do conjunto dominante é `k = n`.

Cada triangulo precisa ter pelo menos um vértice escolhido, pois seu auxiliar
nao tem vizinhos fora do triângulo. Como o limite é `n`, qualquer conjunto
dominante válido escolhe exatamente um vértice por triângulo e nenhum vértice
de cláusula. Assim, toda cláusula precisa ser dominada por um literal escolhido.
Na ida, escolhemos o literal verdadeiro de cada variável. Na volta, o literal
escolhido define o valor da variável; se o escolhido for o auxiliar, podemos
usar qualquer valor. Logo, a fórmula e satisfatével se e somente se o grafo
tem conjunto dominante de tamanho no máximo `n`.

A construção cria `3*n + m` vértices e `3*n + 3*m` arestas, sendo `m` o número
de cláusulas. Portanto, a redução tem tamanho e tempo polinomiais.

## Entrada

O arquivo de entrada é um JSON com `n` e `clausulas`. As variaveis vão de 1
ate `n`; um inteiro positivo representa o literal positivo e um negativo
representa sua negação. Cada cláusula deve ter tres variáveis distintas.

Veja `exemplo.json`.

## Funcoes

- `carregarInstancia(arquivo)` lê a formula e devolve `(n, clausulas)`.
- `reduzir(instancia)` devolve `(numeroVertices, arestas, k)`.
- `verificar(instancia, solucao)` confere se uma lista de vértices domina o grafo.
- `ida(n, clausulas, instancia, atribuicao)` transforma uma atribuição
  satisfatoria em conjunto dominante.
- `volta(n, clausulas, instancia, solucao)` recupera uma atribuição
  satisfatória de um conjunto dominante.

A atribuição é um dicionário como `{1: True, 2: False, 3: True}`. Para a
variável de éndice `i` (começando em zero), os vértices `3*i`, `3*i+1` e
`3*i+2` representam, respectivamente, o literal positivo, o negativo e o
auxiliar. Os vértices das cláusulas começam em `3*n`.

## Testes

Execute `python3 testar.py`. O programa gera 12 formulas aleatorias com
semente fixa e compara um resolvedor de SAT com uma busca de
Conjunto Dominante. Tambem testa as provas de `ida` e `volta`, uma formula
insatisfatível conhecida e um conjunto dominante com vértice auxiliar.

Os resolvedores usam busca exaustiva, por isso os testes usam fórmulas pequenas.
