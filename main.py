from funciones import registrar_empleado, generar_medidas, calcular_promedio, evaluar_promedios

empleados = registrar_empleado(30)
medidas = generar_medidas(200)
promedio = calcular_promedio(medidas)
evaluacion = evaluar_promedios(promedio)

print("resultados")
print(evaluacion)