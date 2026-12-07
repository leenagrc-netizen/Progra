# Librerias para analisis de datos

# Importacion de librerias
import pandas as pd
from pathlib import Path

# Ruta del archivo
RUTA = Path(__file__).parent / "ds_salaries.csv"

# Cargar datos
datos = pd.read_csv(RUTA)

print("Analisis de datos\n".center(50))

