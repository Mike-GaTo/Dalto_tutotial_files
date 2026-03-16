'''
#IMPORTACION BASICA
import Saludos 

#Ejecucion modulo.metodo()
Saludos.saludar("Jorge")
Saludos.despedida("Jorge")
'''

'''
#IMPORTACION BASICA CON ALIAS
import Saludos as holis

#Ejecucion alias.metodo()
print(holis.saludar("Alli"))
print(holis.despedida("Alli"))
'''


#IMPORTACION DE METODOS ESPECIFICOS (a los metodos tambien se les puede aplicar alias)
from Saludos import saludar, despedida


print(saludar("Jessi"))
print(despedida("Jessi"))

'''
#IMPRIMIENDO TODA INFORMACION DE UN MODULO O METODO
print(dir(Saludos))

#IMPRIMIENDO EL NOMBRE REAL DEL MODULO ACTUAL
print(__name__)

#IMPRIMIENDO EL NOMBRE REAL DE UN MODULO IMPORTADO (con o sin alias)
print(Saludos.__name__)
'''

'''
#IMPORTACION DE MODULOS DESDE UNA CARPETA
from Modulos.Saludos import saludar, despedida
'''
