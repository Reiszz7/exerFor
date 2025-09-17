while True:
    import random 
    input("Pressione ENTER para monitorar máquinas")
    soma=0
    for maquina in range (1,101):
        efic=random.randint(0,100)
        print(f"Maquina {maquina} - eficiência= {efic}")
        soma=soma+efic
    soma=soma/100
    print(f"A média das eficiências das máquinas é: {soma}")
