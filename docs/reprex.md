# Bitácora limpieza y decisiones técnicas

Se resumen hallazgos detectados en la auditoría de datos crudos (`ciudad_mexico_p1_4.csv` y `ciudad_mexico_p2_5.csv`) y las reglas aplicadas en `codigo/01_limpiar_datos.py`.

## Hallazgos en datos originales (1,005,518 filas)

* **Encabezados:** Se observó que los 2 archivos tienen exactamente las mismas columnas en formato limpio (minúsculas y sin espacios), por lo que no se aplicó ajuste alguno.
* **Faltantes disfrazados (`"Sin dato"`):** Se detectaron **210,732 filas** que tenían el texto `"Sin dato"` en las columnas de texto (`smca`, `red`, `nombre_estacion`, `clave_estacion`, `nombre_contaminante`, `clave_contaminante`, `unidades`) y valores vacíos (`NaN`) en `fecha`, `hora` y `valor`.
* **Tipos de datos:** La columna `fecha` venía como texto (`str`) con formatos mixtos y `hora` como decimal (`float64`).
* **Duplicados:** Tras descartar las filas vacías, se identificaron **5,789 mediciones repetidas** con la misma llave lógica (`clave_estacion`, `clave_contaminante`, `fecha`, `hora`).

## Reglas de limpieza aplicadas

1. **Estandarización de textos:** Se convirtió el faltante disfrazado `"Sin dato"` a nulo real (`pd.NA`) y se normalizaron las cadenas a minúsculas sin espacios en los extremos como medida preventiva (sin encontrar espacios ocultos previos).
2. **Conversión de tipos:** `fecha` se convirtió a `datetime64` usando `dayfirst=True` (formato día/mes de México) y `hora` a entero `Int64`.
3. **Depuración de registros:** Se eliminaron las `210,732` filas vacías y los `5,789` duplicados, obteniendo **788,997 registros limpios** guardados en `datos/procesados/ciudad_mexico.csv`.

## Criterio normativo del análisis (`02_explorar.py`)

* Se filtró exclusivamente el contaminante **ozono (`o3`)** en **ppm**, aplicando el límite horario máximo permisible de **0.090 ppm** establecido en la Norma Oficial Mexicana **NOM-020-SSA1-2021**.