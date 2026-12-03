from Leitura import ler_sistema, ler_interpolacao
from InterpolacaoLagrange import InterpolacaoLagrange
from FatoracaoLU import FatoracaoLU
from GaussSeidel import GaussSeidel
""
def executar_lu():
    arquivo = input("Caminho do arquivo: ")

    A, b = ler_sistema(arquivo)

    metodo = FatoracaoLU(A, b)

    resultado = metodo.resolver()

    print("\nFATORAÇÃO LU\n--------------------------------")
    print("Matriz A:")
    print(A)

    print("\nVetor b:")
    print(b)

    print("\nSolução do sistema:")
    print(resultado)


def executar_gauss_seidel():
    arquivo = input("Caminho do arquivo: ")

    A, b = ler_sistema(arquivo)

    epsilon = float(input("Informe o epsilon: "))

    metodo = GaussSeidel(A, b, epsilon)

    print("\nGAUSS-SEIDEL\n--------------------------------")

    resultado, iteracoes = metodo.executar()

    print("\nSolução do sistema:")
    print(resultado)

    print("Quantidade de iterações:", iteracoes)

def executar_lagrange():
    arquivo = input("Caminho do arquivo: ")

    x0, y0, x1, y1, valor_x = ler_interpolacao(arquivo)

    metodo = InterpolacaoLagrange(x0, y0, x1, y1)

    resultado = metodo.executar(valor_x)

    print("\nINTERPOLAÇÃO DE LAGRANGE\n--------------------------------")
    print("Pontos:", (x0, y0), "e", (x1, y1))
    print("Valor de x:", valor_x)
    print("Resultado:", resultado)
    

def menu():
   while True:
        print("\nMÉTODOS NUMÉRICOS")
        print("1 - Fatoração LU")
        print("2 - Gauss-Seidel")
        print("3 - Interpolação de Lagrange")
        print("0 - Sair")
        print("--------------------------------")

        opcao = input("Escolha uma opção: ")

        try:
            if opcao == '1':
                executar_lu()

            elif opcao == '2':
                executar_gauss_seidel()

            elif opcao == '3':
                executar_lagrange()

            elif opcao == '0':
                print("Encerrando o programa...")
                break
            else:
                print("Opção inválida!")

        except FileNotFoundError:
            print("Erro: arquivo não encontrado!")

        except ValueError as erro:
            print("Erro:", erro)

        except Exception as erro:
            print("Erro inesperado:", erro)


if __name__ == "__main__":
    menu()
