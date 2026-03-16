#EMPLO GRAFICO DISPERSION

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("D:\\Migue\\Documentos\\Programacion Archivos\\Python\\Tutoriales\\DaltoTutorial\\archivos_problemas_graficos\\dispersion.csv")

#CREANDO EL GRAFICO
sns.scatterplot(x = "tiempo", y = "dinero", data=df)



#MOSTRANDO EL GRAFICO
plt.show()