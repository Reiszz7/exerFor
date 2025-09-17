import random
while True:
    input("Aperte ENTER para realizar os testes de qualidade dos produtos.")
    
    aprovado=0
    reprovado=0

    for prod in range(1,11):
        qualidade=random.randint(65,100)
        
        print(f"Qualidade do produto {prod}: {qualidade}")

        if qualidade>=80:
            aprovado=aprovado+1
        else:
            reprovado=reprovado+1

    percent=(aprovado*100)/10

    print("------------------------------------------------------")
    print(f"Total aprovado: {aprovado} produto(s)")
    print(f"Percentual aprovado: {percent}%")
    print(f"Total de produtos reprovados: {reprovado}")
    print("------------------------------------------------------")