def ler_sistema(arquivo):
    with open(arquivo, 'r') as f:
        linhas = [linha.strip() for linha in f if linha.strip()]

    n = int(linhas[0])

    A = []

    for i in range(1, n + 1):
        linha = list(map(float, linhas[i].split()))
        A.append(linha)

    b = list(map(float, linhas[n + 1].split()))

    return A, b

def ler_interpolacao(arquivo):
    with open(arquivo, 'r') as f:
        linhas = [linha.strip() for linha in f if linha.strip()]

    n = int(linhas[0])

    if n != 2:
        raise ValueError("A interpolação atual aceita apenas dois pontos.")

    x0, y0 = map(float, linhas[1].split())
    x1, y1 = map(float, linhas[2].split())

    valor_x = float(linhas[3])

    return x0, y0, x1, y1, valor_x
