#EMPLO GRAFICO LINEAL

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("D:\\Migue\\Documentos\\Programacion Archivos\\Python\\Tutoriales\\DaltoTutorial\\archivos_problemas_graficos\\pedos.csv")

#CREANDO EL GRAFICO
sns.lineplot(x = "fecha", y = "pedos", data=df)

#CREANDO MANUALMENTE UN PUNTO SEGUN LA COORDENADA INDICADA
plt.plot("01-09", 17, "x")

#MOSTRANDO EL GRAFICO
plt.show()