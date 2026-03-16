#Expresiones regulares

import re

texto = """156. Esta es la primera linea del texto
2 Esta es una segunda linea de texto, un intermedio y beber
3 Y aqui es la final, donde termian el texto"""

#FUNCION QUE ENCUENTRA UNA CADENA INDICADA Y AL PRIMER ENCUENTRO DEVUELVE UN BOOLEANO
resultado1 = re.search("Hola", texto)

#FUNCION QUE ENCUENTRA TODAS LAS COINCIDENCIAS (RESPETANDO MAYUSCULAS) EN UNA LISTA
resultado2 = re.findall("Esta", texto)
#resultado2 = re.findall("esta", texto, flags=re.IGNORECASE)

#print(resultado1) if resultado1 == True else print("Sin coincidencias")


#\d -> Busca digitos numericos del 0 al 9 - Regresa una lista
resultado = re.findall(r"\d", texto)

#\D -> Busca TODO MENOS digitos numericos del 0 al 9 - Regresa una lista
resultado = re.findall(r"\D", texto)

#\w -> Busca digitos alfanumericos y _ (sin importar capitalizaciones) - Regresa una lista
resultado = re.findall(r"\w", texto)

#\W -> Busca TODO MENOS digitos alfanumericos y _ (sin importar capitalizaciones) - Regresa una lista
resultado = re.findall(r"\W", texto)

#\s -> Busca espacios, tabs y saltos de liena - Regresa una lista
resultado = re.findall(r"\s", texto)

#\S -> Busca TODO MENOS espacios, tabs y saltos de liena - Regresa una lista
resultado = re.findall(r"\S", texto)

#. -> Busca TODO MENOS saltos de linea - Regresa una lista
resultado = re.findall(r".", texto)

#\n -> Busca solo saltos de linea - Regresa una lista
resultado = re.findall(r"\n", texto)

#\. -> Busca solo puntos (el \ cancela la operacion del .) - Regresa una lista
resultado = re.findall(r"\.", texto)


#Expresion regular - Busca un numero seguido de un punto seguido de un espacio
resultado = re.findall(r"\d\.\s", texto)


#^ -> Busca el comienzo de una linea (se usa en conjunto con algun texto a la derecha)- Regresa una lista
resultado = re.findall(r"^1", texto)
resultado = re.findall(r"^3", texto, flags=re.M) #Puede buscar en todas las lineas

#$ -> Busca el final de una linea (se usa en conjunto con algun texto a la izquierda)- Regresa una lista
resultado = re.findall(r"texto$", texto, flags=re.M)

#{ } -> Busca la expresion que cumpla con la repeticion indicada - Regresa una lista
resultado = re.findall(r"\d{3}\.", texto)

#{ } -> Busca la expresion que cumpla n cantidad de veces y maximo m cantidad - Regresa una lista
resultado = re.findall(r"\d{1,2}", texto) #Si tienes "ab{3}" la repeticon solo aplica al primer caracter a la izquierda, ejemplo buscara aaab
resultado = re.findall(r"[be]{2}", texto) #Aplica a todo el cinjunto dentro de los corchetes

# | operador OR
resultado = re.findall(r"\d{2,5}|Hola", texto)

print(f"{resultado}\n")


# La cadena en la que se buscarán los patrones
text = "La fecha es 23/06/2021 y el teléfono es +1-555-555-5555"

# El patrón a buscar
pattern = r"\d{2}/\d{2}/\d{4}"

# El texto con el que se reemplazará el patrón
replacement = "Fecha oculta"

# Reemplazar todas las apariciones del patrón en la cadena de texto, (expresion a buscar, remplazo, archivo donde se buscara)
new_text = re.sub(pattern, replacement, text)

# Imprimir el resultado
print("Texto modificado:", new_text)


text = "remplazando todas las vocales por asteriscos"

#[] Busca lios caracteres no estrictamente en ese orden
new_text = re.sub("[aeiou]", "*", text)

print(f"\n{new_text}")