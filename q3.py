#Questão 3:

temp_atual = float(input("Qual é a temperatura atual do ambiente? "))
alguem_no_comodo = int(input("Há alguém no comôdo? \n1 - Sim | 2 - Não: \n"))
janela_aberta = int(input("A janela está aberta? \n1 - Sim | 2 - Não: \n"))

if temp_atual > 24 and alguem_no_comodo == 1 and janela_aberta == 2:
    print("Ligando ar condicionado.")
elif temp_atual > 24 and alguem_no_comodo == 1 and janela_aberta == 1:
    print("Erro: Feche a janela antes de ligar o ar condicionado.")
else:
    print("O ar permanecerá desligado.")