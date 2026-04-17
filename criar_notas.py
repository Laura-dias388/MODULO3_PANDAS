#Criar via python um arquivo chamado notas.txt e escreva nele algumas notas, uma por linha.
arquivo = open("notas.txt", "w") 
arquivo.write("Joao Cleber: 8\n") 
arquivo.write("Maria Fernanda: 9\n") 
arquivo.write("Ana Paula: 7\n")
arquivo.close()