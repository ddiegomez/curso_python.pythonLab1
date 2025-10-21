import math

def ingresar_calificaciones():
    materias = []
    calificaciones = []
    continuar = True
    while continuar:
        materia = str(input("Ingrese el nombre de la materia: "))
        if materia == "":
            print("Debe introducir un nombre para la materia")
            continue
        valor = input(f"Indique la calificación de {materia}: ")
        if valor.replace('.', '', 1).isdigit():
            calificacion = float(valor)
            if (calificacion < 0) or (calificacion > 10):
                print(f"Error. Calificación no guardada. La calificación de {materia} debe ser mayor a 0 y menor a 10")
            else:
                materias.append(materia)
                calificaciones.append(calificacion)
                while True:
                    respuesta = input("¿Desea continuar introduciendo más materias? (s/n): ").lower()
                    if respuesta in ("s", "n"):
                        break
                    else:
                        print("Opción no válida. Debes escribir 's' o 'n'.")
                if respuesta == "n":
                    continuar = False
        else:
            print(f"Error. Calificación no guardada. La calificación de {materia} debe ser un número decimal valido (0.00)")

    return materias, calificaciones

def calcular_promedio(calificaciones):
    promedio = 0
    if len(calificaciones) > 0:
        promedio = sum(calificaciones) / len(calificaciones)
    return promedio


def determinar_estado(calificaciones, umbral):
    aprobadas =[]
    reprobadas = []
    for i in range(len(calificaciones)):
        if calificaciones[i] >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)
    return aprobadas, reprobadas

def encontrar_extremos(calificaciones):
    indice_materia_mayor_puntuacion = 0
    mayor_puntuacion = 0
    indice_materia_menor_puntuacion = 0
    menor_puntuacion = 0
    for i in range(len(calificaciones)):
        if calificaciones[i] > mayor_puntuacion:
            indice_materia_mayor_puntuacion = i
            mayor_puntuacion = calificaciones[i]
        elif calificaciones[i] <= menor_puntuacion:
            indice_materia_menor_puntuacion = i
            menor_puntuacion = calificaciones[i]
    return indice_materia_mayor_puntuacion, indice_materia_menor_puntuacion

def main():
    print("main")
    materias, calificaciones = ingresar_calificaciones()

    print("Lista de materias y sus calificaciones:")
    for i in range(len(materias)):
        materia = materias[i]
        calificacion = calificaciones[i]
        print(f" - {materia}: {calificacion}")
    print(f"El promedio de las calificaciones es: {calcular_promedio(calificaciones)}")

    umbral = 5.0
    aprobadas, reprobadas = determinar_estado(calificaciones, umbral)
    print("Lista de aprobadas:")
    for aprobada in aprobadas:
        materia = materias[aprobada]
        calificacion = calificaciones[aprobada]
        print(f" - {materia}: {calificacion}")

    print("Lista de reprobadas:")
    for reprobada in reprobadas:
        materia = materias[reprobada]
        calificacion = calificaciones[reprobada]
        print(f" - {materia}: {calificacion}")

    mejor, peor = encontrar_extremos(calificaciones)
    print(f"La materia con mejor calificacion es {materias[mejor]} ({calificaciones[mejor]})")
    print(f"La materia con peor calificacion es {materias[peor]} ({calificaciones[peor]})")

    print("Adios!")






if __name__ == "__main__":
    main()