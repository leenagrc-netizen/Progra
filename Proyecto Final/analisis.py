from datos import preparar_datos


def explorar_datos(df):
    exploracion = {
        "registros": len(df),
        "columnas": len(df.columns),
        "valores_nulos": int(df.isnull().sum().sum()),
        "duplicados": int(df.duplicated().sum())
    }
    return exploracion


def menor_limite(df, limite):
    filtro = df[df["salary_in_usd"] < limite]
    return filtro[["job_title", "salary_in_usd"]]

def resumen(df):
    resumen = {
        
        "Salario_total": int(df["salary_in_usd"].sum()),
        "Salario_promedio": float(df["salary_in_usd"].mean()),
        "Salario_maximo": int(df["salary_in_usd"].max()),
        "Salario_minimo": int(df["salary_in_usd"].min()),
        "Salario_mediano": float(df["salary_in_usd"].median())
    }
    return resumen

def salarios_experiencia(df):
    print("Salario promedio por experiencia")
    return df.groupby("experience_level")["salary_in_usd"].mean()

def puestos_mejor_pagados(df):
    return df.groupby("job_title")["salary_in_usd"].mean().sort_values(ascending=False).head(10)
def modalidades_trabajo(df):
    modalidades = {
        0: "Presencial",
        50: "Híbrido",
        100: "Remoto"
    }
    return df["remote_ratio"].value_counts().rename(index=modalidades).to_string()

def residencia_empleados(df):
    return df["employee_residence"].value_counts().head(10).to_string()

def ubicacion_empresas(df):
    return df["company_location"].value_counts().head(10)





#pruebas

if __name__ == "__main__":

    df = preparar_datos()

    if df is not None:

        df = df.copy()
        df = df.drop_duplicates()

        if "Unnamed: 0" in df.columns:
            df = df.drop(columns=["Unnamed: 0"])

        print("\n--- EXPLORACIÓN DE DATOS ---")
        print(explorar_datos(df))



        print("\n--- SALARIOS MENORES A 50000 USD ---")
        print(menor_limite(df, 50000))

        print("\n---- ANÁLISIS DE SALARIOS ----")
        print(resumen(df))

        print("\n--- SALARIOS POR EXPERIENCIA ---")
        print(salarios_experiencia(df))

        print("\n--- PUESTOS MEJOR PAGADOS ---")
        print (puestos_mejor_pagados(df))

        print("\n--- MODALIDADES DE TRABAJO ---")
        print(modalidades_trabajo(df))

        print("\n--- RESIDENCIA DE EMPLEADOS ---")
        print(residencia_empleados(df))

        print("\n--- UBICACIÓN DE EMPRESAS ---")
        print(ubicacion_empresas(df))

