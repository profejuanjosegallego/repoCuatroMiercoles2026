import random
def registrar_empleado(numero_empleados):
    empleados = []
    for _ in range(numero_empleados):
        empleado={
            "nombre": input("Ingrese el nombre del empleado: "),
            "correo": input("Ingrese el correo del empleado: "),
            "contraseña": input("Ingrese la contraseña del empleado: "),
            "cargo": input("Ingrese el cargo del empleado: ")
        }
        empleados.append(empleado)
    return empleados

def generar_medidas(numero_medidas):
    medidas = []
    for _ in range(numero_medidas):
        medida =random.randint(0,450)
        medidas.append(medida)
    return medidas
def calcular_promedio(medidas):
    promedio = sum(medidas) / len(medidas)
    return promedio
def evaluar_promedios(promedio):
    if promedio >0 and promedio <= 250:
        return "apagar turbinas y operar al 50%"
    elif promedio >250 and promedio < 450:
        return "trabajr las turbinas al 100%"
    elif promedio>450:
        return "alarma encendidas, se recomienda abrir puertas "
    else:
        return "alta invalida"