def return_num_primos(max):
    lista = list(range(max + 1))

    return filter(lambda x: x%2!=0, lista)

maximo = int(input("Ingresa numero maximo: "))

print(f"Los numeros impares de 0 a {maximo} son: {list(return_num_primos(maximo))}")