# Reducao de 3-SAT para Conjunto Dominante

Cada variavel vira um triangulo com os vertices do literal positivo, do
literal negativo e um auxiliar. Cada clausula vira um vertice ligado aos tres
literais que aparecem nela. O limite do conjunto dominante e `k = n`.

Cada triangulo precisa ter pelo menos um vertice escolhido, pois seu auxiliar
nao tem vizinhos fora do triangulo. Como o limite e `n`, qualquer conjunto
dominante valido escolhe exatamente um vertice por triangulo e nenhum vertice
de clausula. Assim, toda clausula precisa ser dominada por um literal escolhido.
Na ida, escolhemos o literal verdadeiro de cada variavel. Na volta, o literal
escolhido define o valor da variavel; se o escolhido for o auxiliar, podemos
usar qualquer valor. Logo, a formula e satisfativel se e somente se o grafo
tem conjunto dominante de tamanho no maximo `n`.

A construcao cria `3*n + m` vertices e `3*n + 3*m` arestas, sendo `m` o numero
de clausulas. Portanto, a reducao tem tamanho e tempo polinomiais.

## Entrada

O arquivo de entrada e um JSON com `n` e `clausulas`. As variaveis vao de 1
ate `n`; um inteiro positivo representa o literal positivo e um negativo
representa sua negacao. Cada clausula deve ter tres variaveis distintas.

Veja `exemplo.json`.

## Funcoes

- `carregarInstancia(arquivo)` le a formula e devolve `(n, clausulas)`.
- `reduzir(instancia)` devolve `(numeroVertices, arestas, k)`.
- `verificar(instancia, solucao)` confere se uma lista de vertices domina o grafo.
- `ida(n, clausulas, instancia, atribuicao)` transforma uma atribuicao
  satisfatoria em conjunto dominante.
- `volta(n, clausulas, instancia, solucao)` recupera uma atribuicao
  satisfatoria de um conjunto dominante.

A atribuicao e um dicionario como `{1: True, 2: False, 3: True}`. Para a
variavel de indice `i` (comecando em zero), os vertices `3*i`, `3*i+1` e
`3*i+2` representam, respectivamente, o literal positivo, o negativo e o
auxiliar. Os vertices das clausulas comecam em `3*n`.

## Testes

Execute `python3 testar.py`. O programa gera 12 formulas aleatorias com
semente fixa e compara um resolvedor exato de SAT com uma busca exata de
Conjunto Dominante. Tambem testa as traducoes `ida` e `volta`, uma formula
insatisfativel conhecida e um conjunto dominante com vertice auxiliar.

Os resolvedores usam busca exaustiva, por isso os testes usam formulas pequenas.
