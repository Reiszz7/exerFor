while True:
    input("Pressione ENTER para iniciar o programa")
    import random
    soma=0
    for dia in range (1,31):
        prod=random.randint(200,500)
        print(f"produção do dia: {dia}. Quantidade de produtos produzidos: {prod}")
        print("---------------------------------------------------")
        soma=soma+prod
    print(f"A soma da produção do mês é: {soma}")
    print("----------------------------------------------------")
    media=int(soma)/30
    print("-------------------------------------------------")
    print(f"A média da produção dos 30 dias é: {media}")