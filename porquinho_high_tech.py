# Sorteio do número (aqui o usuário digita o número)
numero = int(input("Digite um número: "))

# PORTAL 1 - Guardião dos Pares
if numero % 2 == 0:
    print("Portal 1 aberto: número é par.")

    # PORTAL 2 - Guardião dos Múltiplos de 3
    if numero % 3 == 0:
        print("Portal 2 aberto: número é múltiplo de 3.")

        # PORTAL 3 - Guardião do Intervalo
        if numero >= 10 and numero <= 30:
            print("Portal 3 aberto: número está entre 10 e 30.")
            print("O cofre mágico se abre!")
        else:
            print("Portal 3 bloqueado: número fora do intervalo.")
    else:
        print("Portal 2 bloqueado: número não é múltiplo de 3.")

else:
    print("Portal 1 bloqueado: número não é par.")