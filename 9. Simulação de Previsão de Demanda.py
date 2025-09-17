import random
while True:
    input("Aperte ENTER para calcular a previsão média de vendas dos produtos.")

    soma=0
    for prod in range(1,11):
        dem=random.randint(500,2500)
        print(f"A previsão de de demanda do produto {prod} é: {dem}")
        soma=soma+dem
    
    media=int(soma/10)

    print(f"A média das demandas do mês é:  {media}")