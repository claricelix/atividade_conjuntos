import random

# Conjunto Universo formado por nomes de frutas (strings)
U = {
    "uva", "laranja", "tangerina", "pera", "pitomba", "caju", "goiaba",
    "mangaba", "murici", "guabiroba", "mirtilo", "morango", "banana", "laranja", "manga", "jaca"
}

MIN_QTD = 4
MAX_QTD = 8


def texto_para_conjunto(entrada):
    # Ex.: "uva, pera, caju" -> {"uva","pera","caju"}
    partes = entrada.split(",")
    frutas = set()

    for p in partes:
        f = p.strip().lower()
        if f != "":
            frutas.add(f)

    return frutas


def ler_conjunto_A():
    # Lê o conjunto A inserido pelo usuário e valida 4 a 8 elementos (sem duplicatas por causa do set)
    while True:
        print("\nDigite o conjunto A com frutas do universo U (separadas por vírgula).")
        entrada = input(f"Conjunto A ({MIN_QTD} a {MAX_QTD} elementos): ")
        A = texto_para_conjunto(entrada)

        if len(A) < MIN_QTD or len(A) > MAX_QTD:
            print(f"Erro: o conjunto A precisa ter entre {MIN_QTD} e {MAX_QTD} elementos.")
            continue

        fora_do_universo = A - U
        if len(fora_do_universo) > 0:
            print("Erro: você digitou frutas que não estão no universo U:", fora_do_universo)
            print("Veja U acima e tente novamente.")
            continue

        return A


def gerar_conjunto_B():
    # Gera o conjunto B aleatoriamente (4 a 8 elementos) a partir do universo U
    k = random.randint(MIN_QTD, MAX_QTD)
    return set(random.sample(list(U), k))


def mostrar_resultados(A, B):
    print("\n" + "-" * 110)
    print("PROGRAMA DE CONJUNTOS (FRUTAS)")
    print("-" * 110)

    print("\nConjuntos:")
    print("U (universo) =", U)
    print("A (usuário)  =", A)
    print("B (aleatório)=", B)

    # Operações  principais da Teoria dos Conjuntos
    uniao = A | B
    intersecao = A & B
    dif_a_b = A - B
    dif_b_a = B - A
    dif_sim = A ^ B

    print("\nOperações:")
    print("A ∪ B =", uniao)
    print("A ∩ B =", intersecao)
    print("A - B =", dif_a_b)
    print("B - A =", dif_b_a)
    print("A Δ B =", dif_sim)

    # Cardinalidades
    print("\nCardinalidades:")
    print("|A| =", len(A))
    print("|B| =", len(B))
    print("|A ∪ B| =", len(uniao))

    # Complementos (em relação a U)
    comp_A = U - A
    comp_B = U - B
    print("\nComplementos (em relação a U):")
    print("U - A =", comp_A)
    print("U - B =", comp_B)


def main():
    print("-" * 110)
    print("Universo U (use apenas essas frutas):")
    print(U)
    print("-" * 110)

    A = ler_conjunto_A()
    B = gerar_conjunto_B()
    mostrar_resultados(A, B)


if __name__ == "__main__":
    main()
