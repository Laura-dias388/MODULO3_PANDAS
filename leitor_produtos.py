# Criar um programa em python que leia o arquivo CSV anterior...

import csv

with open("produtos.csv", mode="r") as arquivo_csv:

  leitor = csv.reader(arquivo_csv)

  for linha in leitor:
    print(linha)