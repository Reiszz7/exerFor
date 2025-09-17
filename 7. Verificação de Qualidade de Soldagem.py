while True:
    input("Presisone ENTER para iniciar o programa")
    import random
    soma=0
    list=[]
    for sold in range(1,11):
        temp=random.randint(1,60)
        print(f"A solda {sold} foi executada em: {temp} minutos")
        soma=soma+(temp)
        if temp>=40:
            list.append(sold)
    media=soma/10
    print(f"A média de tempo das soldas foi: {media}")
    print(f"As soldas que ultrapassaram o tempo estimado foram: {list}")