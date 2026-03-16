#ESCRIBIENDO DATOS EN UN TXT DE FORMA OPTIMIZADA
import os

'''
with open("excersise.txt", "w") as documento:
    print("Documento creado\n")

with open("excersise.txt", "a") as documento:

    num = int(input("¿Cuantos nombres quiere ingresar?\n> "))

    for number in range(num):
        print("Ingrese un nombre y un apellido para el docmuento: ")

        name = input("Nombre: ")
        lastname = input("Apellido: ")

        documento.write(f"{name}, {lastname}\n")
        print()

with open("excersise.txt", "r") as lectura:
    for linea in lectura.readlines():
        print(linea.split(", "))
'''

names = ["Mike", "Ana"]
lastname = ["Torres", "Lopez"]

with open("archivos_problemas\\excersise.txt", "w") as document:
    document.writelines("Los datos son:\n\n")
    [document.writelines(f"Nombre: {n} - Apellido: {l}\n\n----------------\n\n") for n, l in zip(names, lastname)]

os.remove("archivos_problemas\\excersise.txt")