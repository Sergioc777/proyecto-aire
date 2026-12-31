"""02_explorar.py · Tablas y figuras del EDA de las concentraciones de calidad del aire.

Entrada: datos/procesados/ciudad_mexico.csv   (lo genera 01_limpiar_datos.py)
Salidas: resultados/tablas/*.csv · resultados/figuras/*.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")          # dibuja en archivos, sin abrir ventanas
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "datos" / "procesados" / "ciudad_mexico.csv"
TABLAS = RAIZ / "resultados" / "tablas"
FIGURAS = RAIZ / "resultados" / "figuras"
TABLAS.mkdir(parents=True, exist_ok=True)
FIGURAS.mkdir(parents=True, exist_ok=True)

datos = pd.read_csv(ENTRADA)
AZUL, NARANJA = "#2E86AB", "#F18F01"

def guardar(nombre):
    plt.tight_layout()
    plt.savefig(FIGURAS / nombre, dpi=150)
    plt.close()

# Convertir fecha explorar rango temporal
datos["fecha"] = pd.to_datetime(datos["fecha"])

# Tabla 1 · Resumen general
print(f"Total de registros: {len(datos):,}")
print("Rango de fechas exploración:", datos["fecha"].min().date(), "al", datos["fecha"].max().date())
print("Contaminantes disponibles:", datos["clave_contaminante"].unique())

# Filtrar Ozono ("o3") conforme: Norma Oficial Mexicana (NOM-020-SSA1-2021)
ozono = datos[datos["clave_contaminante"] == "o3"].copy()

# Filtramos registros que rebasan los 0.090 ppm
excedencias_o3 = ozono[ozono["valor"] > 0.090]

# Agrupamos por estación: contar horas, obtener pico máximo (ppm)
tabla_excedencias = (
    excedencias_o3.groupby(["clave_estacion", "nombre_estacion"])
    .agg(
        horas_excedencia=("valor", "count"),
        maximo_ppm=("valor", "max"),
    )
    .round(4)
    .sort_values(by="horas_excedencia", ascending=False)
    .reset_index()
)

print("== EXCEDENCIAS (> 0.090 ppm) ==")
print(tabla_excedencias.to_string(index=False))

# Guardar tabla en resultados/tablas/
tabla_excedencias.to_csv(TABLAS / "excedencias.csv", index=False, encoding="utf-8")

# Figura 1 · Excedencias de Ozono por estación (de mayor a menor) · Barras horizontales
plt.figure(figsize=(9, 6))

plt.barh(tabla_excedencias["nombre_estacion"], tabla_excedencias["horas_excedencia"], color=AZUL)
plt.gca().invert_yaxis()

plt.title("Horas con excedencia de Ozono (> 0.090 ppm) · CDMX 2022")
plt.xlabel("Horas que rebasan la norma (NOM-020-SSA1-2021)")
plt.ylabel("Estación de monitoreo")

guardar("excedencias.png")
print("Figura guardada en resultados/figuras/excedencias.png")