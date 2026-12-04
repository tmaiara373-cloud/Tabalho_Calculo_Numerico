# Monitoramento de Poluição Fluvial - Métodos Numéricos (Tema 2)

## 1. Descrição do Projeto

Este projeto aplica métodos numéricos para modelar a coleta de amostras de poluição ao longo do curso de um rio que atravessa uma cidade.

O objetivo é determinar os pontos de coleta, calcular os níveis de poluição em cada ponto e estimar o grau de poluição na região central do trecho analisado.

## 2. Visão Geral do Problema

Uma secretaria de meio ambiente realiza a coleta de amostras de poluição ao longo de um trecho de rio. O problema é dividido em três etapas:

- **Pontos amostrais:** determinados pela resolução do sistema linear S1 (A1 * x = b1).
- **Níveis de poluição:** determinados pela resolução do sistema linear S2 (A2 * y = b2).
- **Estimativa central:** a cidade está localizada no ponto central do trecho analisado, onde o grau de poluição é estimado por interpolação linear de Lagrange.

## 3. Metodologia e Etapas de Cálculo

1. **Fatoração LU (S1):** utilizada para resolver o primeiro sistema linear e obter os pontos amostrais ao longo do rio.

2. **Gauss-Seidel (S2):** utilizado para calcular os níveis de poluição associados aos pontos amostrais. A convergência é verificada pelo critério de Sassenfeld, utilizando precisão de 10^-4.

3. **Ordenação e Interpolação de Lagrange:** os pontos amostrais são ordenados, os valores de poluição são associados a cada ponto e a interpolação linear é aplicada para estimar a poluição na região central.

## 4. Diagrama de Classes

O diagrama de classes apresenta a estrutura do projeto, destacando as classes implementadas, seus relacionamentos e a herança utilizada entre os métodos numéricos.

![Diagrama de Classes](diagrama.png)

## 5. Dados de Entrada

### Sistema Linear S1 - Pontos Amostrais

Matriz A1:

```text
21   3  -4   2  -3
 5   3   0   3   2
 0   2  13   5   1
 2  36   1  -5   3
 1   2  -5   5   5
```

Vetor b1:

```text
320
-38
142
542
-423
```

### Sistema Linear S2 - Níveis de Poluição

Matriz A2:

```text
4   0   2   0  -1
2   9   0   0  -1
0   2   7  -1   0
0   2   0   5  -2
0   3   1   0   9
```

Vetor b2:

```text
95
163
543
-21
657
```

**Precisão utilizada:** 0.0001 (10^-4).

## 6. Resultados Obtidos

### 6.1. Fatoração LU (S1)

Solução encontrada:

```text
[23.0, 7.0, 30.0, -50.0, -12.0]
```

### 6.2. Método de Gauss-Seidel (S2)

**Betas de Sassenfeld:**

```text
[0.75, 0.2777777777777778, 0.22222222222222224, 0.5111111111111111, 0.11728395061728396]
```

**Maior valor de beta:** 0.75.

Como o maior beta é menor que 1, a convergência é garantida pelo critério de Sassenfeld.

**Solução aproximada:**

```text
[1.9999959923897137, 24.00000079729799, 72.00000162839271, 8.999999345265337, 56.99999955330148]
```

**Quantidade de iterações:** 9.

### 6.3. Amostras Ordenadas e Interpolação de Lagrange

Após ordenar os pontos amostrais e associar seus respectivos níveis de poluição, foram obtidos os seguintes resultados:

| Ponto (x) | Poluição (y) |
|:---:|:---:|
| -50.0 | 9.0 |
| -12.0 | 57.0 |
| 7.0 | 24.0 |
| 23.0 | 2.0 |
| 30.0 | 72.0 |

**Dados utilizados na interpolação linear de Lagrange:**

- Primeiro ponto: (-12, 57).
- Segundo ponto: (7, 24).
- Ponto central avaliado: x = -10

**Resultado da interpolação:**

```text
Grau de poluição estimado:53,5263157894
```

## 7. Conclusão

A aplicação dos métodos numéricos permitiu determinar os pontos amostrais, calcular os respectivos níveis de poluição e estimar o grau de poluição na região central do trecho analisado.

A fatoração LU foi utilizada na resolução do primeiro sistema linear, enquanto o método de Gauss-Seidel permitiu resolver o segundo sistema com convergência verificada pelo critério de Sassenfeld.

Por fim, a interpolação linear de Lagrange possibilitou estimar o nível de poluição no ponto central, obtendo como resultado o valor de **53,53**.