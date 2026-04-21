#Questão 1:

estados_sudeste = ["SP", "RJ", "MG", "ES"]

valor_total = float(input("Digite o valor total dos produtos no carrinho: "))
sigla_estado = input("Digite a sigla do seu estado (letras em caixa alta): ")

if sigla_estado in estados_sudeste and valor_total > 150.00:
    valor_frete = 0.0
elif sigla_estado in estados_sudeste and valor_total <= 150.00:
    valor_frete = 15.0
elif sigla_estado not in estados_sudeste:
    valor_frete = 35.0
   
print(f"O valor do frete é {valor_frete}R$ e o valor total é: {valor_total + valor_frete}R$.")