from datos import preparar_datos
from analisis import explorar_datos, menor_limite, resumen, salarios_experiencia, puestos_mejor_pagados, modalidades_trabajo, residencia_empleados, ubicacion_empresas
from graficar import graficar_tendencia, graficar_experiencia
import matplotlib.pyplot as plt


def main():
    df = preparar_datos()
    if df is None:
        input("NO puedo analizar,  no se cargaron los datos. Enter para salir")
        return
   
    else:
        while True:
            print("\n---- SISTEMA DE ANÁLISIS DE SALARIOS ----")
            print("1 - Exploración de datos")
            print("2 - Resumen general de salarios")
            print("3 - Salarios menores a un límite")
            print("4 - Salarios por nivel de experiencia")
            print("5 - Puestos mejor pagados promedio")
            print("6 - Modalidades de trabajo")
            print("7 - Países de residencia de empleados")
            print("8 - Ubicación de las empresas")
            print("9 - Gráfico de salario promedio por año")
            print("10 - Gráfico de salarios por experiencia")
            print("0 - Salir")

            opcion = input("Ingrese una opción: ")

            if opcion == "1":
                print(explorar_datos(df))

            elif opcion == "2":
                data = resumen(df)
                for indicador, valor in data.items():
                    print(f"{indicador}: {valor:,.2f}")

            elif opcion == "3":
                try:
                    limite = int(input("Ingrese el límite salarial en USD: "))
                except ValueError:
                    print("Ingrese un número válido.")
                    continue

                print(menor_limite(df, limite))

            elif opcion == "4":
                print(salarios_experiencia(df))

            elif opcion == "5":
                print(puestos_mejor_pagados(df))

            elif opcion == "6":
                print(modalidades_trabajo(df))

            elif opcion == "7":
                print(residencia_empleados(df))

            elif opcion == "8":
                print(ubicacion_empresas(df))

            elif opcion == "9":
                graficar_tendencia(df, "salarios_por_anio.png")
                plt.show()

            elif opcion == "10":
                graficar_experiencia(df, "salarios_experiencia.png")
                plt.show()

            elif opcion == "0":
                print("Saliendo del programa...")
                break

            else:
                print("Opción no válida. Por favor, elija una opción del 0 al 10.")


if __name__ == "__main__":
    main()