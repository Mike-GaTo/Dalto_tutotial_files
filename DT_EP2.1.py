
def By_age(lista:list):
    return lista[0][1]



asistentes = int(input("¿cuantos compañeros asistieron?: "))

alumnos = []

for alu in range(asistentes):
    name = input("Nombre del alumno?: ")
    age = int(input("Edad del alumno?: "))

    alumnos.append((name, age))
    print("Alumno registrado con exito\n")

orden = sorted(alumnos, key= lambda alu: alu[1])

print(f"El alumno profesor sera: {orden[asistentes-1][0]} y el alumno asistente sera: {orden[0][0]}")