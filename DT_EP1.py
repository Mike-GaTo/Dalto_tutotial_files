t_minimo = float(2.5)
t_promedio = float(4)
t_maximo = float(7)

t_tuto = float(1.5)

def porcentajes(base: float, comparativo: float) -> float:

    percent = ((comparativo / base) - 1) * 100

    return percent

print(f"El curso de Dalto es {porcentajes(t_tuto, t_minimo):.3f}% mas rapido que el minimo")
print(f"El curso de Dalto es {porcentajes(t_tuto, t_promedio):.3f}% mas rapido que el promedio")
print(f"El curso de Dalto es {porcentajes(t_tuto, t_maximo):.3f}% mas rapido que el maximo")


print(f"El curso de Dalto redujo el material crudo en un {porcentajes(t_tuto, 5):.3f}% menos a comparación del promedio")
print(f"El curso de Dalto redujo el material crudo en un {porcentajes(t_tuto, 3.5):.3f}% menos a comparación de su propio material crudo")

print(f"10 horas del curso de Dalto equivalen a {(10*t_promedio)/t_tuto:.1f} horas en otros cursos")
print(f"10 horas de un curso promedio equivalen a {(10*t_tuto)/t_promedio:.1f} horas en cursos de Dalto")
