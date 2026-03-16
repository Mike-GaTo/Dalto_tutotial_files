#LEER ARCHIVOS CSV CON PANDAS

import pandas as pd

data_frame = pd.read_csv("D:\\Migue\\Downloads\\business-operations-survey-2022-business-finance.csv")
data_frame1 = pd.read_csv("D:\\Migue\\Downloads\\business-operations-survey-2022-business-finance.csv")

nombres = data_frame["level"]   #IMPRIME SOLO UNA COLUMNA DE DATOS

#SLICING
cadena = "0123456789"
print(cadena[:])    #IMPRIME TODO
print(cadena[:8])   #IMPRIME DESDE EL COMIENZO HASTA LA POSICION INDICADA (LA ULTIMA POSICION NO SE INCLUYE)
print(cadena[4:])
print(cadena[3:7])  #IMPRIME DESDE EL COMIENZO INDICADO HASTA EL FINAL INDICADO (LA ULTIMA POSICION NO SE INCLUYE)

df_ordenado = data_frame.sort_values("value")#ORDENAR VALORES CON BASE A UNA COLUMNA
#df_ordenado = data_frame.sort_values("value", ascending=False)

datas = pd.concat([data_frame, data_frame1])#JUNTA LOS DATOS DE DOS ARCHIVOS CSV

#por_fila = data_frame.head(4)#SOLO REGRESA DEL INICIO HASTA LAS FILAS INDICADAS
por_fila = data_frame.tail(10)#SOLO REGRESA DESDE EL ULTIMO HASTA LAS FILAS INDICADAS

filas_y_columnas = data_frame.shape #OBTIENE CUANTAS FILAS Y CUANTAS COLUMNAS EXISTEN

df_info = data_frame.describe() #OBTIENE INFORMACIÓN DE UTILIDAD EN ANALISIS DE BASES DE DATOS

df_loc = data_frame.loc[34, "value"] #ACCEDER A UN DATO ESPECIFICO POR FILA Y NOMBRE COLUMNA

df_iloc = data_frame.iloc[34, 2] #ACCEDER A UN DATO ESPECIFICO POR FILA Y COLUMNA

df_iloc_all_rows = data_frame.iloc[:, 5] #ACCEDER A TODAS LAS FILAS DE UNA COLUMNA

df_iloc_all_columns = data_frame.iloc[14,: ] #ACCEDER A TODAS LAS COLUMNAS DE UNA FILA (es igual .loc que .iloc)

df_loc_condition = data_frame.loc[data_frame["value"] > 4000,:] #ACCEDER A UN DATO ESPECIFICO POR FILA Y NOMBRE COLUMNA



print(f"\n{df_loc_condition}")

#print(nombres)