import random
while True:
    input("Aperte ENTER para contabilizar o tempo de operação das máquinas.")

    soma=0

    for mes in range(1,13):
        tempo=random.randint(100, 600)
        print(f"No mês {mes} o tempo de operação foi: {tempo}")
        soma=soma+tempo

    print("---------------------------------------------------")
    print(f"O total de horas de operação foi: {soma}")
    print("---------------------------------------------------")