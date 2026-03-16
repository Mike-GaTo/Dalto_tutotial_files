#

import pandas as pd

df = pd.read_csv("D:\\Migue\\Downloads\\business-operations-survey-2022-business-finance.csv")

#CONVIERTE TODOS LOS REGISTROS DE LA COLUMNA EN STRING
#df["line_code"] = df["line_code"].astype(str)

#print(type(df["line_code"][20]))

#REEMPLAZAR LOS DATOS EN UNA COLUMNA
df["value"] = df["value"].replace({"5": "34"}, inplace=True)

#ELIMINANDO FILAS CON DATOS VACIOS
df = df.dropna()
#df = df.dropna(axis = 1) Elimina columnas con datos faltantes (0 es filas)

#ELIMINANDO FILAS CON DATOS REPETIDOS
df = df.drop_duplicates()

#CREA UN NUEVO CSV CON LA VARIABLE GUARDADA
df.to_csv("D:\\Migue\\Downloads\\New_csv")

print(df["value"])