while True:
    input("Pressione ENTER para iniciar o programa")
    import random
    soma=0
    for hora in range (1,13):
        print("----------------------------------------------------------------")
        print(f"Hora: {hora}. Somatório de temperaturas até o momento: {soma}ºC")
        print("----------------------------------------------------------------")
        for min in range (1,61):
            temp=random.randint(100,2000)
            print(f"minuto {min} - temperatura {temp}ºC")
            soma=soma+temp

    soma=soma/720
    print(f"A média total das temperaturas é: {soma}ºC")

