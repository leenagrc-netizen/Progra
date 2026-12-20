
import matplotlib.pyplot as plt


# 1. GRÁFICO DE SALARIO PROMEDIO POR AÑO
def graficar_tendencia(datos, archivo):
    salarios = datos.groupby("work_year")["salary_in_usd"].mean().sort_index()

    grafico = salarios.plot(
        kind="line",
        title="Evolución del salario promedio por año",
        xlabel="Año",
        ylabel="Salario promedio (USD)",
        figsize=(10, 6),
        marker="o"
    )

    plt.tight_layout()
    plt.savefig(archivo)

    return grafico


# 2. GRÁFICO DE SALARIO PROMEDIO POR EXPERIENCIA
def graficar_experiencia(datos, archivo):
    salarios = datos.groupby("experience_level")["salary_in_usd"].mean()

    salarios = salarios.reindex(["EN", "MI", "SE", "EX"])

    grafico = salarios.plot(
        kind="bar",
        title="Salario promedio según nivel de experiencia",
        xlabel="Nivel de experiencia",
        ylabel="Salario promedio (USD)",
        figsize=(10, 6)
    )

    plt.tight_layout()
    plt.savefig(archivo)

    return grafico


# PRUEBAS
if __name__ == "__main__":
    from datos import preparar_datos

    datos = preparar_datos()

    if datos is not None:
        graficar_tendencia(datos, "salarios_por_anio.png")
        plt.show()
        plt.close()

        graficar_experiencia(datos, "salarios_experiencia.png")
        plt.show()
        plt.close()
