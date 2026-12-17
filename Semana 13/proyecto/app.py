"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if _ _name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
from datos import preparar_datos

from analisis import (comparar_anios, resumen, filtrar_periodo, promedios, menor_limite)
from graficos import (graficar_tendencias, graficar_periodo)


def main():
   df = preparar_datos()
   if df is None:
      input("NO puedo analizar, no se cargaro los datos... Enter salir")
      return
   else:
      while True:
         print("\n---- SISTEMA DE ANÁLISIS DE NACIMIENTOS Y DEFUNCIONES ----")
         print("1 - Resumen general")
         print("2 - Ver un periodo")
         print("3 - Años con saldo menor que un límite")
         print("4 - Año récord de nacimientos y de defunciones")
         print("5 - Mi pregunta")
         print("6 - Gráfico de tendencia")
         print("7 - Gráfico de un periodo")
         print("0 - Salir")
         opcion = input("Ingrese una opción: ")
         
         if opcion == "1":
            data = resumen(df,)
            for indicador, valor in data.items():
               print(f"Indicador {indicador}: {valor:,.0f}")   
         elif opcion == "2":
            try:
               inicio = int(input("Ingrese el año inicial: "))
               fin = int(input("Ingrese el año final: "))
            except ValueError:
               print("Por favor, ingrese un número válido para los años.")
               continue
            print(filtrar_periodo(df, inicio, fin))
         elif opcion == "3":
            try:
               limite = int(input("Ingrese el límite de saldo: "))
            except ValueError:
               print("Por favor, ingrese un número válido para el límite.")
               continue
            print(menor_limite(df, limite))
         elif opcion == "4":
            print(promedios(df))
         elif opcion == "5":
            anio1 = int(input("Ingrese el primer año: "))
            anio2 = int(input("Ingrese el segundo año: "))

            print(comparar_anios(df, anio1, anio2)) 
         elif opcion == "6":
            print(graficar_tendencias(df))
         elif opcion == "7":
            print(graficar_periodo(df))
         elif opcion == "0":
            input("Saliendo del programa... Presione Enter para continuar")
            break
         else:
            print("Opción no válida. Por favor, elija una opción del 0 al 7.")
if __name__ == "__main__":
   main()