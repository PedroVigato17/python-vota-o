sabores = ["frango", "portuguesa", "peperoni", "doritos"]
votos = [0, 0 , 0, 0,]
sair = int(input("Digite 1 para continuar votação e 0 para encerrar"))
votos_invalidos = 0
voto = int(input("Qual sua escolha? "))
while sair != 0:
    print("Qual deve ser o sabor de pizza de sexta?(frango, portuguesa, peperoni ou doritos) ")
    len(sabores)
    for i in range(len(sabores)):
        print("Qual sabor você escolhe: ")
        sabor_escolhido = input("")

        print(f'{i + 1} - {sabores[i]}')
        if votos == 0:
            break
        elif voto >= 1 and voto <= len(sabores):
            posicao = voto -1
            voto[posicao] = voto[posicao] +1
            votos_validos = votos_validos +1 
        else:
            print("Voto invalido")
            votos_invalidos +1
print("Apuração")
votos_totais = votos_invalidos + votos_validos
for i in range(len(sabores)):
    print("Votos totais", votos_totais)
    print("Votos invalidos", votos_invalidos)
    print("Votos validos", votos_validos)
    print("O sabor mais votado foi:", )

            

    

