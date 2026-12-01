#===================================================
# Nombre del estudiante: Leiner de Jesús Ramírez Cambar
# Grupo: 213022_138
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
#===================================================

def calcular_horas_semanales(horas_dias):
    total = 0
    for horas in horas_dias:
        total += horas
    return total


def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_reporte(matriz_recursos):
    print("\n" + "=" * 65)
    print(f"{'RECURSO':<18} | {'TOTAL HORAS':<15} | {'CLASIFICACIÓN DE JORNADA'}")
    print("=" * 65)

    for fila in matriz_recursos:
        nombre = fila[0]
        horas_semana = fila[1:]

        total = calcular_horas_semanales(horas_semana)
        estado = clasificar_jornada(total)

        print(f"{nombre:<18} | {total:<15} | {estado}")

    print("=" * 65 + "\n")


def agregar_recurso_prueba(matriz_recursos):
    print("\n--- Registro de nuevo recurso ---")
    nombre = input("Nombre del trabajador: ").strip()
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    nuevo_registro = [nombre]

    for dia in dias:
        while True:
            try:
                horas = float(input(f"Horas trabajadas el {dia}: "))
                if horas < 0 or horas > 24:
                    print("Ingrese un valor válido entre 0 y 24 horas.")
                else:
                    nuevo_registro.append(horas)
                    break
            except ValueError:
                print("Entrada inválida. Ingrese solo números.")

    matriz_recursos.append(nuevo_registro)
    print(f"\nRecurso '{nombre}' agregado correctamente.")


def main():
    # Matriz base: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo_trabajo = [
        ["Carlos Mendoza", 8, 8, 8, 8, 8],
        ["Laura Gómez", 9, 8.5, 9, 8, 9.5],
        ["Andrés Rojas", 7, 8, 8, 7.5, 8],
        ["Sofía Martínez", 10, 9, 8, 9, 8]
    ]

    while True:
        print("=== CONTROL DE JORNADA LABORAL SEMANAL ===")
        print("1. Ver reporte de horas de la matriz base (4 recursos)")
        print("2. Agregar un nuevo recurso para probar en vivo")
        print("3. Salir")

        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            mostrar_reporte(equipo_trabajo)
        elif opcion == "2":
            agregar_recurso_prueba(equipo_trabajo)
            mostrar_reporte(equipo_trabajo)
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida. Intente nuevamente.\n")


if __name__ == "__main__":
    main()