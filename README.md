# EDA de las concentraciones de calidad del aire

¿Cómo es la calidad del aire en la CDMX? Análisis exploratorio de un total de 1,005,518 respuestas: limpieza de datos, tablas, gráficas y una presentación generada desde el análisis.

Esta carpeta trae **solo lo necesario**: los datos originales, el código y la presentación. Las tablas, las figuras y la presentación en HTML **las genera usted** siguiendo los pasos.

## Contenido

```
proyecto-aire/
├── README.md                      # este archivo
├── requirements.txt               # librerías y versiones
├── .gitignore
├── datos/crudos/
│   ├── LEEME.md                   # origen y problemas conocidos de los datos
│   └── ciudad_mexico_p1_4.csv     # datos originales: NO se modifican
│   └── ciudad_mexico_p2_5.csv     # datos originales: NO se modifican
├── datos/procesados/
│   └── ciudad_mexico.csv          # datos resultado de procesamiento
├── codigo/
│   ├── 01_limpiar_datos.py        # crea datos/procesados/ciudad_mexico.csv
│   ├── 02_explorar.py             # crea resultados/tablas/ y resultados/figuras/
│   └── 03_verificar.py            # compara sus resultados con los esperados
├── presentacion/
│   ├── presentacion_quarto.qmd   # presentacion principal a convertir
│   ├── presentacion_quarto.html  # presentacion convertida o renderizada
│   ├── presentacion.ipynb        # notebook con diapositivas a convertir
│   └── presentacion.slides.html  # presentacion con diapositivas exportadas
├── docs
│    └── reprex.md                 # Bitácora de limpieza
├── resultados/figuras
│    └── excedencias.png           # Imagenes del analisis
├── resultados/tablas
     └── excedencias.csv           # resultado del analisis
```

## Requisitos

- **Python 3.13.15 o superior** (en una terminal: `python --version` en Windows, `python3 --version` en macOS).
- No necesita instalar nada más: las librerías y Quarto se instalan en el paso 3.

## Pasos

Ejecute **todos los comandos desde la carpeta `proyecto-aire`** (la que contiene este README).

**1. Abrir la carpeta.** En VS Code: *File → Open Folder → proyecto-aire* y abra la terminal (*Terminal → New Terminal*).
✔ La terminal muestra la ruta terminando en `proyecto-aire`.

**2. Crear y activar el entorno virtual.**

| Windows | macOS |
|---|---|
| `python -m venv .venv` | `python3 -m venv .venv` |
| `.venv\Scripts\activate` | `source .venv/bin/activate` |

✔ Aparece `(.venv)` al inicio de la línea. Si cierra la terminal, vuelva a activarlo.

**3. Instalar las librerías** (tarda unos minutos):

```
pip install -r requirements.txt
```
✔ Termina sin mensajes `ERROR`.

**4. Limpiar los datos:**

```
python codigo/01_limpiar_datos.py
```
✔ Muestra `Filas: 1,005,518 → 788,997` y `Guardado: datos/procesados/ciudad_mexico.csv`.

**5. Generar tablas y figuras:**

```
python codigo/02_explorar.py
```
✔ Muestra 1 tablas y 1 figuras, que aparecen en `resultados/tablas/` y `resultados/figuras/`.

**6. Verificar los resultados:**

```
python codigo/03_verificar.py
```
✔ Todas las líneas con ✅ y el mensaje `🎉 Todo coincide con los resultados esperados.`

**7. Generar la presentación:**

```
quarto render presentacion/presentacion_quarto.qmd
```
✔ Muestra `Output created: presentacion_quarto.html`. Ábrala con doble clic en `presentacion/presentacion_quarto.html` y avance con las flechas del teclado.

## Indicador principal

Para cada estación $i$, el total de **horas de excedencia** ($H_i$) respecto a la Norma Oficial Mexicana **NOM-020-SSA1-2021** ($\text{límite} = 0.090\text{ ppm}$) se define como:

$$H_i = \sum_{t=1}^{N_i} \mathbb{I}\left(C_{i,t} > 0.090\text{ ppm}\right)$$

donde $C_{i,t}$ es la concentración horaria de ozono ($\text{O}_3$) en la estación $i$ durante la hora $t$, $N_i$ es el total de horas válidas medidas y $\mathbb{I}(\cdot)$ vale $1$ cuando se rebasa la norma y $0$ en caso contrario.

## Resultados esperados

| Resultado | Valor |
|---|---|
| Registros después de limpiar | 788,997 (de 1,005,518 filas) |
| Figuras | `excedencias.png` |
| Presentación | `presentacion/presentacion_quarto.html` 5 diapositivas y `presentacion/presentacion.slides.html` (2 diapositivas + notas) |

### Vista previa de resultados

<div align="center">
  <img src="resultados/figuras/excedencias.png" alt="Horas con excedencia de Ozono por estación" width="650">
</div>

<details>
<summary><b>Ver resumen del Top 5 estaciones con más excedencias (clic para desplegar)</b></summary>

| Clave | Estación | Horas > 0.090 ppm | Máximo (ppm) |
|---|---|---|---|
| `cca` | Centro de Ciencias de la Atmósfera | 598 | 0.169 |
| `sfe` | Santa Fe | 413 | 0.172 |
| `ped` | Pedregal | 352 | 0.166 |
| `ajm` | Ajusco Medio | 320 | 0.163 |
| `mgh` | Miguel Hidalgo | 311 | 0.152 |
</details>

## Si algo falla

| Mensaje | Qué hacer |
|---|---|
| Windows: «la ejecución de scripts está deshabilitada» al activar | Ejecute una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` en PowerShell, o use la terminal *Command Prompt* con `.venv\Scripts\activate.bat` |
| `ModuleNotFoundError: No module named 'pandas'` | El entorno no está activo: repita el paso 2 y luego el 3 |
| `command not found: quarto` o «quarto no se reconoce» | Active el entorno (paso 2) y ejecute `pip install quarto-cli` |
| `FileNotFoundError: ... ciudad_mexico.csv` | Ejecute primero el paso 4 |
| `can't open file 'codigo/01_limpiar_datos.py'` | No está en la carpeta `proyecto-aire`: vuelva al paso 1 |
| `StopIteration` al generar la presentación | El archivo `.qmd` debe estar dentro de `proyecto-aire/presentacion/` |

## Qué subir a GitHub

Todo, **excepto** la carpeta `.venv/` y los archivos `.csv` pesados de `datos/` (ya están excluidos en `.gitignore`): la documentación (`README.md`, `LEEME.md`), el código, los resultados (`resultados/tablas/`, `resultados/figuras/`) y la presentación en HTML como evidencia de que el proyecto se ejecutó.

## Autoría

Equipo #2 · Introducción a la Ciencia de Datos · Uso académico.