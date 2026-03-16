#ARCHIVOS TXT

'''
#SOLO LECTURA
with open("texto.txt", "r") as textito:
    print(textito.read())
'''

#SOLO ESCRITURA, SI NO ENCUENTRA ARCHIVO LO CREA
with open("texto.txt", "w") as textito:

    #.write() REESCRIBE TODO EL ARCHIVO
    textito.write("Sumele maestro")

    #".writelines" ESCRIBE SIN BORRAR
    textito.writelines("\nMas aun mas")

'''
#SOLO AGREGA TEXTO
with open("texto.txt", "a") as textito:
    textito.write("Sin borrar eh")
'''