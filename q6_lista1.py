#Questões 6

numero_tentativas = int(input("Insira o número de tentativas de login falhas: "))
dispositivo_nao_reconhecido = int(input("Tentou acessar de um dispositivo não reconhecido? \n1 - SIM | 2 - NÃO\n"))

if numero_tentativas >= 3 or dispositivo_nao_reconhecido == 1:
    alerta_seguranca = True
else:
    alerta_seguranca = False

if alerta_seguranca == True:
    print("Conta bloqueada temporariamente por motivos de segurança.")
else:
    print("Acesso liberado. Nenhuma atividade suspeita.")
