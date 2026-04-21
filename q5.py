#Questão 5

inventario = ["espada", "frasco_vazio", "mapa", "flor_de_fogo", "moedas"]

if "frasco_vazio" in inventario and "flor_de_fogo" in inventario:
    print("Você criou uma Poção de Cura com sucesso!")
else:
    print("Materiais insufientes. Você precisa de um frasco vazio e uma flor de fogo.")

if "poeira_magica" not in inventario:
    print("Dica: Você não possui Poeira Mágica para poções avançadas.")
else:
    print("Dica: Você possui Poeira Mágica para poções avançadas.")
