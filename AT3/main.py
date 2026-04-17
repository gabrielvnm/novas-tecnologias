import pacotes

matriz1 = [[1,2],[3,4],[5,6]]
matriz2 = [[1,2],[3,4]]
matriz3 = [[5,6],[7,8]]

matriz1 = transpor_matriz(matriz1)
print("matrizes transpostas:")
for linha in matriz1:
    print(linha)

print("")
print("multiplicação 2*3:")
matriz = multiplicar_matriz(matriz2,matriz3)
if (matriz):
    for linha in matriz:
        print(linha)
