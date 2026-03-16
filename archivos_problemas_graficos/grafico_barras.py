#EMPLO GRAFICO DE BARRAS

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("D:\\Migue\\Documentos\\Programacion Archivos\\Python\\Tutoriales\\DaltoTutorial\\archivos_problemas_graficos\\cofla_ingresos.csv")

#CREANDO EL GRAFICO
sns.barplot(x = "fuente", y = "ingresos", data=df)

#SUMA TODOS LOS REGISTROS DE UNA COLUMNA
total_ingresos = df["ingresos"].sum()

print(f"El total de ingresos es de ${total_ingresos} dolares")

#MOSTRANDO EL GRAFICO
plt.show()