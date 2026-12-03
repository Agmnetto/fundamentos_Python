#autor Álvaro Netto
#projeto listas

#listas de desejos 
#
desejos = ['dinheiro',' carro','ps5','viagem']
print(desejos)
# adicionar um item a lista 
desejos.append('mac')
print(desejos)

#alterar o conteúdo de posição
#mudar carro para bmw
desejos[1]='bmw'
print(desejos)

#deletar um item da lista
#exluir bmw
del desejos[1]
print(desejos)

#inserir um novo desejo na posição 1
desejos.insert (1,'dodge')
print(desejos)

#ordernar a listas
desejos.sort()
print(desejos)
