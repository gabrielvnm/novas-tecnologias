def transpor_matriz(matriz):
    matriz = [[matriz[i][j] for i in range(len(matriz))] for j in range(len(matriz[0]))]
    return matriz

def multiplicar_matriz(matriz1, matriz2):
    
    linhas1 = len(matriz1)
    colunas1 = len(matriz1[0])
    linhas2 = len(matriz2)
    colunas2 = len(matriz2[0])

    if (linhas2) == (colunas1):
        matriz3 = [[0 for _ in range(colunas2)] for _ in range(linhas1)]
        for i in range(linhas1):
            for j in range(colunas2):
                for k in range(colunas1):  # or rows_B
                    matriz3[i][j] += matriz1[i][k] * matriz2[k][j]
        return matriz3
    else:
        print("Matrizes incompativeis! Tente novamente")
        return None