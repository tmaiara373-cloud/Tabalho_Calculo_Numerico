

from FatoracaoLU import FatoracaoLU
from GaussSeidel import GaussSeidel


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
            print("Interpolação de Lagrange ainda n esta implementada.")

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
