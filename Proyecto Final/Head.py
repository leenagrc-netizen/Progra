# Librerias para analisis de datos

# Importacion de librerias
import pandas as pd
from pathlib import Path

# Ruta del archivo
RUTA = Path(__file__).parent / "ds_salaries.csv"

# Cargar datos
datos = pd.read_csv(RUTA)


#Datos con los que voy a trabajar y limpieza

datos = datos.drop(columns=["Unnamed: 0"])
datos = datos.drop_duplicates()

#otros datos
experiencia = datos["experience_level"].value_counts()


#promedios, minimo y maximo
def calculo_salarios():
    
    promedio = datos["salary_in_usd"].mean()
    minimo = datos["salary_in_usd"].min()
    maximo = datos["salary_in_usd"].max()
    return promedio, minimo, maximo


# Nivel de experiencia
jr = experiencia["EN"]
sr = experiencia["SE"]
mi = experiencia["MI"]
ex = experiencia["EX"]


#sALARIO POR EXPERIENCIA

salario_experiencia = datos.groupby("experience_level")["salary_in_usd"].mean()


#MODALIDAD DE TRABAJO

# Modalidad de trabajo
modalidad = datos["remote_ratio"].value_counts()


# Analisis geografico
residencia = datos["employee_residence"].value_counts()
empresas = datos["company_location"].value_counts()


# Analisis del tamaño de las empresas
tamano = datos["company_size"].value_counts()
