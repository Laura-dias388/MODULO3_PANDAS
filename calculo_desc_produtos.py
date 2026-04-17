#Criar um novo arquivo CSV chamado produtos_desconto.csv...

import csv

with open("produtos.csv", mode="r", newline="") as arquivo_csv:

    leitor = csv.reader(arquivo_csv)

    with open("produtos_desconto.csv", mode="w", newline="") as novo_arquivo:

        escritor = csv.writer(novo_arquivo)

        for linha in leitor:

            if linha[0] == "ID":
                escritor.writerow(linha)
            else:
                preco = float(linha[2])
                novo_preco = preco * 0.90

                nova_linha = [linha[0], linha[1], round(novo_preco, 2)]

                escritor.writerow(nova_linha)