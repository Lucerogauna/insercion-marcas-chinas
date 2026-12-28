# El avance de las marcas chinas en Argentina

Proyecto de Business Intelligence sobre la participación de las marcas chinas en las inscripciones de vehículos livianos (enero 2025 a noviembre 2026), con datos abiertos de la DNRPA.

**Demo:** https://insercion-marcas-chinas.streamlit.app/

## Qué se puede ver

- KPI de participación nacional por mes
- Mapa y ranking por provincia
- Top 10 de marcas chinas
- Evolución mensual
- KPIs acumulados comparados contra 2025
- Cambio de participación por marca
- Evolución por origen de fabricación

## Hallazgos

Datos de enero 2025 a noviembre 2026, con la lista completa de marcas.

- Participación YTD (enero a noviembre): **2,1% en 2025 y 10,3% en 2026**.
- Unidades chinas en ese período: de 11.429 a 49.972 (4,4 veces), con el total de livianos 12% abajo.
- Noviembre 2026: CABA lidera (22,9%) y Chubut queda última (2,0%).
- BYD fue la marca china líder en noviembre 2026.

## Competencia y origen (enero a noviembre, 2026 contra 2025)

- Las marcas chinas ganaron 8,2 puntos; Volkswagen (-3,4), Renault (-3,0), Peugeot (-2,0) y Toyota (-1,7) fueron las que más perdieron.
- Fabricación nacional: de 38,6% a 30,2%. Importado de Brasil (Protocolo 21, A.C.E. 14): de 48,9% a 42,8%. Importado de otros países: de 12,5% a 27,1%. En total, los importados pasaron de 61,4% a 69,8%, con unidades casi iguales (339.260 y 339.699).
- Son cambios simultáneos: no prueban que las marcas chinas los hayan causado.

## Metodología

- **ETL:** Python y pandas, con un CSV por mes.
- **Alcance:** inscripciones iniciales nacionales e importadas de autos, SUV, todo terreno, pick-ups, furgones y utilitarios.
- **Participación:** unidades de marcas chinas / total de unidades livianas.
- **Marca china:** según el capital de la propietaria (incluye MG). Se excluyen Volvo, Lotus y Smart por criterio propio, y FONIX hasta verificar su origen. La lista completa está en `analisis.py`.

## Modelo de datos y tablero en Power BI

Modelo estrella en SQLite (`modelo.sql`, cargado con `cargar.py`): tabla de hechos de inscripciones y dimensiones de fecha, provincia, marca, tipo y origen. Tablero en Power BI con medidas DAX de market share, YTD y variación interanual, en tres páginas: Resumen, Territorio y Competencia.

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Para regenerar los resúmenes, descargar los CSV mensuales en una carpeta `datos/` y correr `python evolucion.py`, `python competencia.py` y `python origen.py`.

## Estructura

| Archivo | Función |
| --- | --- |
| `app.py` | App interactiva |
| `evolucion.py` | Genera los resúmenes |
| `competencia.py`, `origen.py` | Comparación por marca y por origen |
| `analisis.py` | Filtros y lista de marcas |
| `provincia_mes.csv`, `marca_mes.csv`, `competencia.csv`, `origen_mes.csv` | Datos agregados |
| `provincias.geojson` | Límites provinciales |

## Fuentes y limitaciones

- [DNRPA, inscripciones iniciales de autos](https://datos.gob.ar/dataset/justicia-inscripciones-iniciales-autos)
- [API Georef](https://apis.datos.gob.ar/georef/api/v2.0/provincias.geojson)

Las inscripciones aproximan las ventas y la provincia es la del registro del trámite. El mapa y los valores por provincia excluyen los registros sin provincia informada. No se publican los datos originales porque incluyen información de titulares.

## Autora

Lucero Gauna · [LinkedIn](https://linkedin.com/in/lucerogauna) · [GitHub](https://github.com/Lucerogauna)
