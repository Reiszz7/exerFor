while True:
    print("----------------------------------------------")
    input("Pressione ENTER para inciar o programa")
    import random
    soma=0
    for h in range (1,25):
        print("----------------------------------------------")
        print(f"Hora {h}: Consumo até agora: {soma}")
        for maq in range (1,11):
            cons=random.randint(5,20)

            print(f"A maquina {maq} consumiu {cons} kWh")
            soma=soma+cons
    print("----------------------------------------------")
    print(f"A soma total do consumo das máquinas é: {soma}")