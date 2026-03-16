#SERIE FIBONACCI - ENTRE 0 Y UN NUMERO DADO

def return_fibonacci(maxi):

    a, b = 0, 1
    list_fibo = [0]

    for i in range(maxi+1):
        if b > maxi:
            return list_fibo
        else:
            list_fibo.append(b)
            a, b = b, a+b



maximo = int(input("Ingresa numero maximo: "))

lista = return_fibonacci(maximo)

print(lista)