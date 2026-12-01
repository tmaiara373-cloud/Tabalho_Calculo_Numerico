import math
from SistemaLinear import SistemaLinear


class GaussSeidel(SistemaLinear):

    def __init__(self, A, b, epsilon):
        super().__init__(A, b)
        self.epsilon = epsilon

    def verificar_convergencia(self):
        n = len(self.A)
        beta = [0.0] * n

        for i in range(n):

            if self.A[i][i] == 0:
                raise ValueError("A diagonal possui zero.")

            soma = 0

            for j in range(n):
                if j < i:
                    soma += abs(self.A[i][j]) * beta[j]
                elif j > i:
                    soma += abs(self.A[i][j])

            beta[i] = soma / abs(self.A[i][i])

        maior_beta = max(beta)

        return beta, maior_beta

    def executar(self):
        beta, maior_beta = self.verificar_convergencia()

        print("Betas de Sassenfeld:", beta)
        print("Maior beta:", maior_beta)

        if maior_beta < 1:
            print("Convergência garantida pelo critério de Sassenfeld.")
        else:
            print("O critério de Sassenfeld não garante convergência.")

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