class InterpolacaoLagrange:

    def __init__(self, x0, y0, x1, y1):
        self.x0 = x0
        self.y0 = y0
        self.x1 = x1
        self.y1 = y1
    def executar(self, x):

        L0 = (x - self.x1) / (self.x0 - self.x1)
        L1 = (x - self.x0) / (self.x1 - self.x0)

        resultado = self.y0 * L0 + self.y1 * L1

        return resultado