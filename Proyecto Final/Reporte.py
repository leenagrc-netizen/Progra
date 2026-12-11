# Librerias para analisis de datos

# Importacion de librerias
import pandas as pd
from pathlib import Path



# Ruta del archivo
RUTA = Path(__file__).parent / "ds_salaries.csv"

# Cargar datos
datos = pd.read_csv(RUTA)

print("\n=== Analisis de datos ===".center(50))

print("Calculo de salarios en dolares anualmente\n".center(50))

salary = {
    "Promedio": [datos["salary_in_usd"].mean()],
    "Maximo": [datos["salary_in_usd"].max()],
    "Minimo": [datos["salary_in_usd"].min()]
}


df = pd.DataFrame(salary)
print(df)
