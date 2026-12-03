from sistema_linear import SistemaLinear
import numpy as np 

class FatoracaoLU(SistemaLinear):
    def __init__(self, A, b):
        super().__init__(A, b)
        self.L = None
        self.U = None

    def fatorar(self):
        n = len(self.A)

        self.L = np.eye(n)
        self.U = np.array(self.A, dtype = float)

        for k in range(n): 
            if abs(self.U[k][k]) < 1e-12: 
                raise ValueError("Pivô nulo. Necessário pivotamento.")

                for i in range (k + 1, n): 
                    fator = self.U[i][k] / self.U[k][k]
                    self.L[i][k] = fator 

                    for j in range(k, n):
                        self.U[i][j] -= fator * self.U[k][j]
                        self.U[i][j] -= fator * self.U[k][j]
        return self.L, self.U

    def resolver(self):
        if self.L is None or self.U is None:
            self.fatorar()

            n = len(self.b)

            # Resolução do sistema Ly = b
            y = np.zeros(n)

            for i in range(n):
                soma = 0

                for j in range(i):
                    soma += self.L[i][j] * y[j]
                    
                y[i] = (self.b[i] - soma) / self.L[i][i]

            # Resolução do sistema Ux = y
            x = np.zeros(n)

            for i in range(n - 1, -1, -1):
                soma = 0

                for j in range(i + 1, n):
                    soma += self.U[i][j] * x[j]

                x[i] = (y[i] - soma) / self.U[i][i]

            return x
