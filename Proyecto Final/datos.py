
from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "ds_salaries.csv"


def cargar_datos(ruta):
    try:
        datos = pd.read_csv(ruta)
        return datos

    except FileNotFoundError:
        print(f"No se encontró el archivo: {ruta}")
        return None


def preparar_datos():
    datos = cargar_datos(RUTA)

    if datos is None:
        return None

    return datos


if __name__ == "__main__":
    print("Este es datos.py: la única puerta de entrada a los datos")

    datos = preparar_datos()

    if datos is not None:
        print(datos.head())

    print("\nPrueba de archivo inexistente:")
    resultado = cargar_datos("archivo_que_no_existe.csv")
    print(resultado)
