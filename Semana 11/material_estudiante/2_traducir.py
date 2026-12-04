"""Parte 3 — Traducir entre los dos lentes.

Cada ejercicio trae una versión resuelta y usted escribe la otra.
Use SU propio código; verificar.py comprueba el resultado.
"""
import pandas as pd


def contar_aprobados_nativo(filas: list, minimo: float) -> int:
    cantidad = 0
    for fila in filas:
        if fila["promedio"] >= minimo:
            cantidad += 1
    return cantidad


def contar_aprobados_pandas(df: pd.DataFrame, minimo: float) -> int:
    return (df["promedio"] >= minimo).sum()


def promedio_examen_pandas(df: pd.DataFrame) -> float:
    return df["examen"].mean()


def promedio_examen_nativo(filas: list) -> float:
    suma = 0
    cantidad = 0

    for fila in filas:
        suma += fila["examen"]
        cantidad += 1

    return suma / cantidad
