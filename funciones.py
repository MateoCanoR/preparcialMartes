import random

def resgistrar_empleado(id,nombre,documento,contraseña):
    empleado ={}
    empleado["id"] = id
    empleado["nombre"] = nombre
    empleado["documento"] = documento
    empleado["contraseña"] = contraseña
    return empleado

def acceder_plataforma(documento, documento_bd, contraseña, contraseña_bd):
    for intento in range(1, 4):
        if documento == documento_bd and contraseña == contraseña_bd:
            print("Bienvenido")
            return True
        else:
            print(f"Fallaste perr@{intento}")
    return False

def simular_medicion(numero_medidas, rango_inicial, rango_final):
    mediciones = []
    for _ in range(numero_medidas):
        medida = random.randint(rango_inicial,rango_final)
        mediciones.append(medida)
    return mediciones

def calcular_promedio(mediciones):
    return sum(mediciones)/len(mediciones)

def clasificar_medida(promedio):
    if promedio >0 and promedio <= 250:
        print("Apagar sistema")
    elif promedio > 250 and promedio <=400:
        print("Ok")
    elif promedio > 400:
        print("Alarma")
    else:
        print("Revisar sus medidas")