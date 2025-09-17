while True:
    input("Pressione ENTER para inciar o programa")
    soma=0
    import random
    for dia in range (1,31):
        print(f"dia: {dia}")
        cons=random.randint(200,500)
        print(f"O material teve o consumo de: {cons}")
        soma=soma+cons
    media=int(soma/30)
    print(f"A média de estoque do material é: {media}")
