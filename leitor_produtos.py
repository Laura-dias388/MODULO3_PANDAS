import csv

with open("produtos.csv", mode="r") as arquivo_csv:

  leitor = csv.reader(arquivo_csv)

  for linha in leitor:
    print(linha)