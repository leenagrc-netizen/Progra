"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea


import pandas as pd
from pathlib import Path

# Cargar CSV
RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

# Crear columna Razon
datos["Razon"] = datos["Nacimientos"] / datos["Defunciones"]

# Filtrar filas con Razon menor que 2
pocos = datos.loc[
    datos["Razon"] < 2,
    ["Año", "Razon"]
]

# Top 5 años con más nacimientos
top5 = datos.sort_values(
    "Nacimientos",
    ascending=False
)[["Año", "Nacimientos"]].head(5)

# Calcular el saldo de nacimientos menos defunciones
saldo = datos["Nacimientos"] - datos["Defunciones"]

# Encontrar el año con el menor saldo
anio_menor_saldo = datos.loc[saldo.idxmin(), "Año"]


# Mostrar resultados
print("\n--- POCOS (Razón menor que 2) ---")
print(pocos)

print("\n--- TOP 5 AÑOS CON MÁS NACIMIENTOS ---")
print(top5)

print("\n--- AÑO CON MENOR SALDO ---")
print(anio_menor_saldo)

print("\nCantidad de filas en pocos:", len(pocos))