
words = str(input("Ingrese texto: "))

words_count = words.split()
i = 0

for word in words_count:
    if len(word) > 1:
        i += 1
    else:
        pass

tiempo = i/2

if tiempo > 60:
    print("para flaco tampoco te pedi un testamento")
else:
    print(f"La persona tarda {i/2} segundos en decir el texto")

print(f"La persona dijo {i} palabras")

print(f"Dalto lo hubiera leido en {tiempo*0.7} segundos")