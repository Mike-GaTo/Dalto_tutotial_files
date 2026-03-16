#CREANDO UNA EXCEPCION PROPIA

def Suma():

    a = input("Ingresa numero 1: ")
    b = input("Ingresa numero 2: ")

    try:
        c = int(a) + int(b)
    except Exception as e:
        print("Error al ingresar un dato")
        print(f"Error: {e}\n{type(e).__name__}")
    else:
        print(f"La suma de esos dos numeros es {c}")
    finally:
        print("Ejecucion completa")



class MiException(Exception):
    def __init__(self, err):
        print(f"Impresionante, cometiste el error: {err}")


try:
    raise MiException("No")
except:
    print("Que no vuelva a pasar")