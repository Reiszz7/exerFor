while True:
    input("Pressione ENTER para iniciar um programa")
    import random
    soma=0
    for prod in range (1,201):
        stat=["sim", "não"]
        defei=random.choice(stat) 
        print(f"a peça {prod} está defeitosa?: {defei}")
        if defei=="sim":
            soma=soma+1
    print(f"O total de peças defeituosas são: {soma}")
    porcen=soma/200
    porcen=porcen*100
    print(f"A porcentagem de peças defeituosas é: {porcen}")