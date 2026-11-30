import math
from sistema_linear import SistemaLinear


class GaussSeidel(SistemaLinear):

    def __init__(self, A, b, epsilon):
        super().__init__(A, b)
        self.epsilon = epsilon

    def executar(self):
        n = len(self.A)
        x = [0.0] * n

        for iteracao in range(10000):
            x_anterior = x.copy()

            for i in range(n):
                soma = 0

                for j in range(n):
                    if j != i:
                        soma += self.A[i][j] * x[j]

                x[i] = (self.b[i] - soma) / self.A[i][i]

            erro = math.sqrt(sum(
                (x[i] - x_anterior[i]) ** 2 for i in range(n)
            ))

            if erro < self.epsilon:
                return x, iteracao + 1

        raise ValueError("O método não convergiu.")
