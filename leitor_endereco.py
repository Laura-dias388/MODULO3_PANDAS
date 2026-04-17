import csv

print("=" *30)

with open("dados.csv", mode="r") as arquivo_csv:

  leitor = csv.reader(arquivo_csv)

  print("Aqui estão os dados do arquivo dados.csv")
  for linha in leitor:
    print(linha)