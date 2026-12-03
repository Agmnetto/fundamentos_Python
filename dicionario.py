#autor: Álvaro Netto
# projeto: dicionario

escola = {
    # chave: valor
    "salas":"sala_12",
    "localização":"p19",
    "qtd_lugares":"17",
    "caracteristica":"ti"
}
#acessando dados de um dicionario
print(f'sala disponivel: {escola["salas"]}')

# adicionando item no dicionario
escola["iluminação"]="led"
print(f'iluminação da sala{escola["iluminação"]}')
