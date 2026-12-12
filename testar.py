#random gera formulas com sinais e variaveis sorteados
#a semente fixa permite repetir os mesmos testes quando algo falha
#assert interrompe o teste se algum resultado estiver errado
#na comparacao principal, a formula aparece junto com o erro
#primeiro comparamos as respostas dos dois resolvedores
#depois conferimos ida e volta com o verificador e o avaliador da formula
#product monta um caso impossivel para garantir um teste insatisfativel
#tambem testamos a volta com auxiliar e a leitura do arquivo json

import random
from itertools import product

from trabalho import (
    avaliarFormula, carregarInstancia, ida, reduzir, resolverDominante, resolverSat,
    verificar, volta,
)


def gerarFormula(gerador):
    n = gerador.choice((3, 4))
    numeroClausulas = gerador.randint(10, 18)
    clausulas = []
    for _ in range(numeroClausulas):
        variaveis = gerador.sample(range(1, n + 1), 3)
        clausula = [variavel * gerador.choice((-1, 1)) for variavel in variaveis]
        clausulas.append(clausula)
    return n, clausulas


def testarFormula(n, clausulas):
    instancia = reduzir((n, clausulas))
    atribuicaoSat = resolverSat(n, clausulas)
    solucaoDominante = resolverDominante(instancia)

    assert (atribuicaoSat is not None) == (solucaoDominante is not None), (n, clausulas)
    if atribuicaoSat is not None:
        solucaoIda = ida(n, clausulas, instancia, atribuicaoSat)
        assert verificar(instancia, solucaoIda)

        atribuicaoVolta = volta(n, clausulas, instancia, solucaoDominante)
        assert avaliarFormula(n, clausulas, atribuicaoVolta)

    return atribuicaoSat is not None


def main():
    gerador = random.Random(2026)
    totalSatisfativeis = 0
    for indiceTeste in range(12):
        n, clausulas = gerarFormula(gerador)
        satisfativel = testarFormula(n, clausulas)
        totalSatisfativeis += satisfativel
        print(f"Aleatorio {indiceTeste + 1:02d}: {'SAT' if satisfativel else 'UNSAT'}")

    clausulasImpossiveis = []
    for sinais in product((-1, 1), repeat=3):
        clausulasImpossiveis.append([sinal * (indice + 1)
                                     for indice, sinal in enumerate(sinais)])
    assert not testarFormula(3, clausulasImpossiveis)

    n = 3
    clausulas = [[1, 2, 3]]
    instancia = reduzir((n, clausulas))
    solucaoComAuxiliar = [0, 5, 8]
    assert verificar(instancia, solucaoComAuxiliar)
    assert avaliarFormula(n, clausulas,
                         volta(n, clausulas, instancia, solucaoComAuxiliar))

    n, clausulas = carregarInstancia("exemplo.json")
    assert testarFormula(n, clausulas)

    print(f"12 formulas aleatorias: {totalSatisfativeis} SAT, "
          f"{12 - totalSatisfativeis} UNSAT")
    print("Casos extras: UNSAT garantido, vertice auxiliar e leitura passaram.")


if __name__ == "__main__":
    main()
