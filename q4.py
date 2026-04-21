#Questão 4:

idade = int(input("Informe a sua idade: "))

if idade >= 18:
    renda_mensal = float(input("Informe a sua renda mensal: "))
    emprestimo_desejado = float(input("Informe o valor do empréstimo desejado: "))
   
    limite_max_credito = 5 * renda_mensal
   
    if emprestimo_desejado > limite_max_credito:
        print("Empréstimo negado: O valor desejado excede o limite permitido para a sua renda.")
    else:
        print(f"Empréstimo aprovado com sucesso no valor de {emprestimo_desejado}R$.")
else:
    print("Empréstimo negado: Cliente menor de idade!")