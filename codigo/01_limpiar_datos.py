"""01_limpiar_datos.py · Limpia los datos de las concentraciones de calidad del aire.

Entrada: datos/crudos/ciudad_mexico_p1_4.csv y datos/crudos/ciudad_mexico_p2_5.csv   (NO se modifican)
Salida:  datos/procesados/ciudad_mexico.csv
"""
from pathlib import Path

import pandas as pd

# Raíz del proyecto: la carpeta padre de codigo/, sin importar desde dónde se ejecute
RAIZ = Path(__file__).resolve().parents[1]
ENTRADA1 = RAIZ / "datos" / "crudos" / "ciudad_mexico_p1_4.csv"
ENTRADA2 = RAIZ / "datos" / "crudos" / "ciudad_mexico_p2_5.csv"
SALIDA = RAIZ / "datos" / "procesados" / "ciudad_mexico.csv"

datos1 = pd.read_csv(ENTRADA1, encoding="utf-8", low_memory=False)
datos2 = pd.read_csv(ENTRADA2, encoding="utf-8", low_memory=False)
datos = pd.concat([datos1, datos2], ignore_index=True)

filas_originales = len(datos)

# Validemos nulos antes de procesar
filas_antes = len(datos)
nulos_antes = datos.isna().sum()

# 1. Textos: sin espacios, en minúsculas, "sí" → "si" y faltantes disfrazados → NA
FALTANTES = ["", "n/a", "?", "-", "sin dato"]

for col in datos.select_dtypes(include=["object", "string"]).columns:
    datos[col] = datos[col].str.strip().str.lower()
    datos[col] = datos[col].replace({"sí": "si"})
    datos[col] = datos[col].replace(FALTANTES, pd.NA)

# Validemos nulos después de procesar
filas_despues = len(datos)
nulos_despues = datos.isna().sum()

print(f"Filas totales -> Antes: {filas_antes:,} | Después: {filas_despues:,}")
print("\nComparación nulos (Antes vs Después):")
comparacion = pd.DataFrame({"Antes": nulos_antes, "Después": nulos_despues})
print(comparacion)

# 2. Convertimos tipos de datos correctos por las columnas identificadas: fecha, hora y valor
print("ANTES:\n", datos[["fecha", "hora", "valor"]].dtypes)

datos["fecha"] = pd.to_datetime(datos["fecha"], dayfirst=True, format="mixed", errors="coerce")
datos["valor"] = pd.to_numeric(datos["valor"], errors="coerce")
datos["hora"] = pd.to_numeric(datos["hora"], errors="coerce").astype("Int64")

print("\nDESPUÉS:\n", datos[["fecha", "hora", "valor"]].dtypes)
print("\nAños encontrados 'fecha':", datos["fecha"].dt.year.dropna().unique())
print("Nulos 'fecha' después de convertir:", datos["fecha"].isna().sum())

# 3. Duplicados: primero identificamos filas idénticas, luego por llave: estación, contaminante, fecha y hora
print("Filas idénticas:", datos.duplicated().sum())

columnas_clave = ["clave_estacion", "clave_contaminante", "fecha", "hora"]
print("Mediciones repetidas:", datos.duplicated(subset=columnas_clave).sum())

# 4. Ahora quitamos filas duplicdas y vacias para obtener un resultado limpio
filas_antes = len(datos)
datos = datos.dropna(subset=["fecha", "hora", "valor", "clave_estacion", "clave_contaminante"])

datos = datos.drop_duplicates()
datos = datos.drop_duplicates(subset=columnas_clave)

print("Filas antes:", filas_antes)
print("Filas limpias:", len(datos))

SALIDA.parent.mkdir(parents=True, exist_ok=True)
datos.to_csv(SALIDA, index=False, encoding="utf-8")

print(f"Filas: {filas_originales:,} → {len(datos):,}")
print(f"Guardado: {SALIDA.relative_to(RAIZ)}")