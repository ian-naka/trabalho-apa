#json le a formula do arquivo; itertools percorre as possibilidades nos testes
#validar a formula evita clausulas fora do formato pedido
#cada variavel vira um triangulo: positivo, negativo e auxiliar
#cada clausula vira um vertice ligado aos seus tres literais; o limite e n
#verificar confere o limite e se todos os vertices foram dominados
#avaliar a formula confere as atribuicoes sem depender da reducao
#ida escolhe um literal verdadeiro em cada triangulo
#volta usa o vertice escolhido; se for auxiliar, deixa a variavel falsa
#os dois resolvedores tentam todas as opcoes, por isso usamos instancias pequenas

import json
from itertools import combinations, product


def validarFormula(n, clausulas):
    if type(n) is not int or n < 0:
        raise ValueError("O numero de variaveis deve ser um inteiro nao negativo.")

    for clausula in clausulas:
        if len(clausula) != 3:
            raise ValueError("Cada clausula deve ter exatamente tres literais.")
        if any(type(literal) is not int or literal == 0 or abs(literal) > n
               for literal in clausula):
            raise ValueError("A clausula tem um literal invalido.")
        if len({abs(literal) for literal in clausula}) != 3:
            raise ValueError("Os literais da clausula devem usar variaveis distintas.")


def carregarInstancia(arquivo):
    with open(arquivo, encoding="utf-8") as entrada:
        dados = json.load(entrada)

    n = dados["n"]
    clausulas = dados["clausulas"]
    validarFormula(n, clausulas)
    return n, clausulas


def verticeLiteral(literal):
    inicioTriangulo = 3 * (abs(literal) - 1)
    return inicioTriangulo if literal > 0 else inicioTriangulo + 1


def reduzir(instancia):
    n, clausulas = instancia
    validarFormula(n, clausulas)

    arestas = []
    for indiceVariavel in range(n):
        primeiro = 3 * indiceVariavel
        arestas.extend([
            (primeiro, primeiro + 1),
            (primeiro, primeiro + 2),
            (primeiro + 1, primeiro + 2),
        ])

    for indiceClausula, clausula in enumerate(clausulas):
        verticeClausula = 3 * n + indiceClausula
        for literal in clausula:
            arestas.append((verticeClausula, verticeLiteral(literal)))

    numeroVertices = 3 * n + len(clausulas)
    return numeroVertices, arestas, n


def verificar(instancia, solucao):
    numeroVertices, arestas, limite = instancia
    if len(solucao) > limite or len(solucao) != len(set(solucao)):
        return False
    if any(type(vertice) is not int or vertice < 0 or vertice >= numeroVertices
           for vertice in solucao):
        return False

    dominados = set(solucao)
    escolhidos = set(solucao)
    for origem, destino in arestas:
        if origem in escolhidos:
            dominados.add(destino)
        if destino in escolhidos:
            dominados.add(origem)

    return len(dominados) == numeroVertices


def avaliarFormula(n, clausulas, atribuicao):
    if any(indice not in atribuicao for indice in range(1, n + 1)):
        return False

    for clausula in clausulas:
        clausulaEhVerdadeira = False
        for literal in clausula:
            valor = atribuicao[abs(literal)]
            if (literal > 0 and valor) or (literal < 0 and not valor):
                clausulaEhVerdadeira = True
                break
        if not clausulaEhVerdadeira:
            return False
    return True


def ida(n, clausulas, instancia, atribuicao):
    if not avaliarFormula(n, clausulas, atribuicao):
        raise ValueError("A atribuicao nao satisfaz a formula.")

    solucao = []
    for indice in range(1, n + 1):
        literal = indice if atribuicao[indice] else -indice
        solucao.append(verticeLiteral(literal))

    if not verificar(instancia, solucao):
        raise ValueError("A instancia nao corresponde a formula.")
    return solucao


def volta(n, clausulas, instancia, solucao):
    if not verificar(instancia, solucao):
        raise ValueError("O conjunto nao domina o grafo.")

    escolhidos = set(solucao)
    atribuicao = {}
    for indiceVariavel in range(n):
        verticePositivo = 3 * indiceVariavel
        atribuicao[indiceVariavel + 1] = verticePositivo in escolhidos

    if not avaliarFormula(n, clausulas, atribuicao):
        raise ValueError("A instancia nao corresponde a formula.")
    return atribuicao


def resolverSat(n, clausulas):
    for valores in product((False, True), repeat=n):
        atribuicao = {indice + 1: valor for indice, valor in enumerate(valores)}
        if avaliarFormula(n, clausulas, atribuicao):
            return atribuicao
    return None


def resolverDominante(instancia):
    numeroVertices, _, limite = instancia
    for tamanho in range(min(limite, numeroVertices) + 1):
        for candidatos in combinations(range(numeroVertices), tamanho):
            if verificar(instancia, candidatos):
                return list(candidatos)
    return None
