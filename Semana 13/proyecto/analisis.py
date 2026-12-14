"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE su respuesta con return.
Dentro de las funciones: no use print ni input, y no lea el CSV.
La tabla que reciben ya trae la columna "Saldo".

FUNCIÓN GUIADA
  1. filtrar_periodo(datos, inicio, fin)
       Devuelva solo las filas cuyo Año esté entre inicio y fin, ambos incluidos.

RETOS
  2. anios_saldo_menor(datos, limite)
       Devuelva las filas con Saldo menor que limite, mostrando solo las columnas
       "Año" y "Saldo".

  3. resumen(datos)
       Devuelva un diccionario con estas claves exactas:
         "anios"                → cantidad de registros
         "total_nacimientos"    → suma de los nacimientos
         "total_defunciones"    → suma de las defunciones
         "promedio_nacimientos" → promedio de los nacimientos

  4. anio_mayor(datos, columna)
       Busque la fila con el valor más alto en esa columna y devuelva una tupla
       (año, valor). Los dos deben ser números enteros.

  5. mi_pregunta(datos)                      ← LA INVENTA USTED
       Invente UNA pregunta propia sobre estos datos y respóndala con código.
       - Escriba la pregunta, en una oración, como docstring de la función.
       - Devuelva algo (tabla, número, diccionario o tupla); no use print.
       - No modifique la tabla recibida.
       - Debe funcionar con cualquier tabla de este formato.
       - No puede repetir una función que ya existe en el proyecto.
          calcule Años con saldo menor que un límite dinamico
PRUEBAS
  6. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a cada función y muestre lo que devuelve.

Ejecute:  python proyecto/analisis.py
Compruebe: python verificar.py analisis

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea


def resumen(df):
     resumen = {
          "anios" : len(df),
          "total_nacimientos" : int(df['Nacimientos'].sum()),
          "total_defunciones" : int(df['Defunciones'].sum()),
          "promedio_nacimientos" : float(df['Nacimientos'].mean())
     
     }
     return resumen
def filtrar_periodo(df, inicio, fin):
     filtro = (df["Año"] >= inicio) & (df["Año"] <= fin)
     return df.loc[filtro]

def promedios(df):
     promedios = {
          "Año con mas nacimientos": int(df.loc[df['Nacimientos'].idxmax(), 'Año']),
          "Año con mas defunciones": int(df.loc[df['Defunciones'].idxmax(), 'Año']),
          "Año con menos nacimientos": int(df.loc[df['Nacimientos'].idxmin(), 'Año']),
          "Año con menos defunciones": int(df.loc[df['Defunciones'].idxmin(), 'Año'])
     }
     return promedios



def menor_limite (df, limite):
     filtro = df[df['Saldo'] < limite]
     return filtro[['Año', 'Saldo']]

def comparar_anios(df, anio1, anio2):
    datos = df[df["Año"].isin([anio1, anio2])]

    if len(datos) < 2:
        return {"error": "Años no encontrados"}

    return {
        "mayor_nacimientos": int(datos.loc[datos["Nacimientos"].idxmax(), "Año"]),
        "mayor_defunciones": int(datos.loc[datos["Defunciones"].idxmax(), "Año"])
    }

if __name__ == "__main__":
     from datos import preparar_datos
     df = preparar_datos()
     anio1 = int(input("Ingrese el primer año: "))
     anio2 = int(input("Ingrese el segundo año: "))

     print(comparar_anios(df, anio1, anio2))