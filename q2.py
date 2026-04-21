#Questão 2:

salario_atual = float(input("Qual é o seu salário atual? "))
tempo_empresa = int(input("Qual é o seu tempo de empresa? "))
nota_avaliacao = int(input("Qual é a sua nota de avaliação (de 1 a 5)? "))
valor_bonus = 0

if 1 <= nota_avaliacao <= 5 and tempo_empresa >= 0:
    if nota_avaliacao == 5 and tempo_empresa > 10:
        valor_bonus = salario_atual * 0.2
        salario_atual += valor_bonus
    elif nota_avaliacao == 5 or (nota_avaliacao == 4 and tempo_empresa > 5):
        valor_bonus = salario_atual * 0.1
        salario_atual += valor_bonus
    else:
        print("O funcionário não tem direito a bônus!")
    print(f"O valor do bônus é {valor_bonus}R$ e o salário total a receber esse mês é {salario_atual}R$")

else:
    print("Operação inválida! Digite os dados corretamente.")