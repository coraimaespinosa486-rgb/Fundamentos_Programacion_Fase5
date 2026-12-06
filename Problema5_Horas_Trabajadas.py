empleados = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 8, 9, 8],
    ["Marta", 7, 8, 7, 8, 8],
    ["Pedro", 10, 9, 9, 8, 9]
]
def calcular_horas(horas):
    return sum(horas)
def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"
for empleado in empleados:
    print("Empleado:", empleado[0])
    total_horas = calcular_horas(empleado[1:])
    print("Horas trabajadas:", total_horas)
    print("Clasificación:", clasificar_jornada(total_horas))

