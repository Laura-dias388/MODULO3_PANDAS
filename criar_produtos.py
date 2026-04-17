#Criar via programa em python um arquivo CSV chamado produtos.csv...

import csv

dados = [
    ["ID", "Produto", "Preco"],
    [1, "Produto A", 10.53],
    [2, "Produto B", 20.79],
    [3, "Produto C", 15.32],
    [4, "Produto D", 200.50]
    ]

with open("produtos.csv", mode="w", newline="") as arquivo_csv:

  escritor = csv.writer(arquivo_csv)

  escritor.writerows(dados)