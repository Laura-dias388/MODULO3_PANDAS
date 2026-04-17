#Criar um programa em python que leia o arquivo notas.txt criado anteriormente
# arquivo = open("notas.txt", "r")

#conteudo = arquivo.read()#Lê o arquivo inteiro.
#conteudo = arquivo.readline()#Lê uma linha de cada vez.
#conteudo = arquivo.readlines()#Lê todas as linhas, retornando uma lista.

# for linha in arquivo:
#   print(linha.strip())

arquivo = open("notas.txt", "a")
arquivo.write("\nJoao Aquino: 10")

arquivo2 = open("notas.txt", "r")
conteudo = arquivo2.read()

print(conteudo.strip())

# print(conteudo)

arquivo.close()