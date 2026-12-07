
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 5: Cálculo de horas laborales semanales

# Matriz de trabajadores y horas trabajadas
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["María", 9, 8, 10, 9, 8],
    ["Andrés", 7, 8, 7, 8, 8],
    ["Laura", 9, 9, 8, 9, 10]
]

# Función para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


# Mostrar encabezado del programa
print("=" * 55)
print("REPORTE DE HORAS LABORALES SEMANALES")
print("=" * 55)

# Recorrer la matriz de trabajadores
for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]

    total, clasificacion = calcular_jornada(horas)

    print(f"Trabajador: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 55)

print("Fin del programa")
