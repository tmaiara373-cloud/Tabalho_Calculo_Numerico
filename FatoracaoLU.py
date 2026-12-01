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
                        self.U[i][j] -= fator * self U[k][j]
        return self.L, self.U

