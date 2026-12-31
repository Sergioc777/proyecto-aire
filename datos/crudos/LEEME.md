# Datos Crudos — Calidad del Aire CDMX (2022)

- **Fuente:** Plataforma Nacional de Datos Abiertos (`datos.gob.mx`) — Concentraciones horarias validadas sobre calidad del aire de las estaciones de monitoreo de la Ciudad de México.
- **Portales de descarga:**
  - Gases (`CO`, `NO2`, `SO2`, `O3`): https://www.datos.gob.mx/dataset/concentraciones_validadas_calidad_aire_entidad_federativa/resource/ca9335fb-a7fb-439f-90e9-a1f8e23a567d
  - Partículas (`PM10`, `PM2.5`): https://www.datos.gob.mx/dataset/concentraciones_validadas_calidad_aire_entidad_federativa/resource/f313ba25-25db-45c3-9b46-7e9189136113
- **Formato y licencia:** CSV · Creative Commons Attribution 4.0 (CC BY 4.0).
- **Fecha de descarga:** 29 de diciembre de 2026.
- **Archivos incluidos (excluidos de GitHub por tamaño en `.gitignore`):**
  - `ciudad_mexico_p1_4.csv`: Contiene los contaminantes criterio gaseosos (CO, NO2, SO2 y O3).
  - `ciudad_mexico_p2_5.csv`: Contiene material particulado (PM10 y PM2.5).
- **Nota:** Los archivos estan intactos como respaldo original. Toda la limpieza se realiza en `codigo/01_limpiar_datos.py`.
- **Columnas y unidades:** O₃, NO₂, SO₂ y CO en ppm · PM10 y PM2.5 en µg/m³ (columnas: clave_estacion, nombre_estacion, clave_contaminante, fecha, hora, valor, unidades).)
