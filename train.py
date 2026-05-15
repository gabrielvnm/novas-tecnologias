import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('train.csv')
df["Survived"] = df["Survived"].astype(bool)

print("Linhas,Colunas")
print(df.shape)
print("Tipos de dado")
print(df.dtypes)
print(df.describe())

sobreviventes = df["Survived"].value_counts()
sobreviventes.index = ["Não sobreviveu", "Sobreviveu"]
plt.pie(sobreviventes.values, labels=sobreviventes.index, autopct="%1.1f%%")
plt.title("Sobrevivencia")
plt.show()

filter_sobreviventes = df[df["Survived"] == True]
print("Número de sobreviventes:")
print(filter_sobreviventes["Survived"].count())
sobreviventes = filter_sobreviventes["Pclass"].value_counts()
sobreviventes.index = ["Primeira", "Segunda","Terceira"]

plt.pie(sobreviventes.values, labels=sobreviventes.index, autopct="%1.1f%%")
plt.title("Classe dos sobreviventes")
plt.show()

sobreviventes = filter_sobreviventes["Sex"].value_counts()

plt.pie(sobreviventes.values, labels=sobreviventes.index, autopct="%1.1f%%")
plt.title("Sexo dos sobreviventes")
plt.show()

plt.hist(df["Age"], bins=10)
plt.title('Distribuição de idades dos passageiros')
plt.xlabel("Idade")
plt.ylabel("Frequência")
plt.show()

sobreviventes = filter_sobreviventes["Age"].value_counts()

plt.hist(filter_sobreviventes["Age"], bins=10)
plt.title('Distribuição de idades dos sobreviventes')
plt.xlabel("Idade")
plt.ylabel("Frequência")
plt.show()