import random

def registrar_empleados(numero_empleados):

    empleados = [
    ]

    for _ in range(numero_empleados):
        empleado = {
            "nombre":input("Digita tu nombre: "),
            "correo":input("Digita tu correo: "),
            "contraseña":input("Digita tu contraseña: "),
            "cargo":input("Digita tu cargo: ")
        }
        empleados.append(empleado)
    return empleados

def generar_medidas(numero_medidas):

    medidas = []

    for _ in range(numero_medidas):
        medida = random.randint(0,450)
        medidas.append(medida)
    return medidas

def calcular_promedio(medidas):

    promedio = sum(medidas)/len(medidas)
    return promedio

def evaluar_promedio(promedio):
    if promedio > 0 and <= 250:
        return "apagar turbinas y operar al 50%"
    elif promedio > 250 and <= 450:
        return "operando con normalidad"
    elif promedio > 450:
        return "alarma encendida, se recomienda abrir puertas"
    else:
        return "dato invalido"