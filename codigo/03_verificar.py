"""03_verificar.py · Compara sus resultados con los esperados.

Ejecútelo después de 01_limpiar_datos.py y 02_explorar.py (y, si quiere, después de la presentación).
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
errores = 0

def revisar(descripcion, correcto, detalle=""):
    global errores
    if correcto:
        print("✅ " + descripcion)
    else:
        print("❌ " + descripcion + " -> " + detalle)
        errores = errores + 1

# 1. Revisar existan archivos generados
limpio = RAIZ / "datos" / "procesados" / "ciudad_mexico.csv"
revisar("Datos limpios guardados", limpio.exists(), "Ejecute 01_limpiar_datos.py")

figura = RAIZ / "resultados" / "figuras" / "excedencias.png"
revisar("Gráfica de excedencias guardada", figura.exists(), "Ejecute 02_explorar.py")

tabla_exc = RAIZ / "resultados" / "tablas" / "excedencias.csv"
revisar("Tabla de excedencias guardada", tabla_exc.exists(), "Ejecute 02_explorar.py")

# 2. Revisar que las cifras y el orden sean correctos
if limpio.exists():
    df_limpio = pd.read_csv(limpio)
    revisar("Total de registros limpios = 788,997", len(df_limpio) == 788997, f"Obtuvo {len(df_limpio):,}")

if tabla_exc.exists():
    r = pd.read_csv(tabla_exc)
    revisar("La tabla tiene 21 estaciones", len(r) == 21, f"Obtuvo {len(r)}")
    
    orden_correcto = r["horas_excedencia"].iloc[0] >= r["horas_excedencia"].iloc[-1]
    revisar("Estaciones ordenadas de mayor a menor", orden_correcto, "Revise el orden en 02_explorar.py")

# 3. Revisar si ya existe la presentación en Quarto y Jupyter
html = RAIZ / "presentacion" / "presentacion_quarto.html"
if html.exists():
    print("✅ Presentación Quarto HTML generada")
else:
    print("⏳ Presentación Quarto HTML aún no generada (siguiente paso)")

slides_jupyter = RAIZ / "presentacion" / "presentacion.slides.html"
if slides_jupyter.exists():
    print("✅ Presentación Jupyter (.slides.html) generada")
else:
    print("⏳ Presentación Jupyter aún no generada")

if errores == 0:
    print("\n🎉 Todo coincide con los resultados esperados.")
else:
    print(f"\n⚠️ Se encontraron {errores} error(es).")