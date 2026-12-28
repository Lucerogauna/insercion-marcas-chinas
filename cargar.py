import sqlite3
import pandas as pd
from pathlib import Path

codigo = Path("analisis.py").read_text(encoding="utf-8")
exec(codigo[codigo.index("livianos ="):codigo.index('df = df[df["automotor_tipo')])
exec(codigo[codigo.index("chinas = ["):codigo.index('df["es_china"]')])

columnas = {"automotor_tipo_descripcion": "tipo",
            "automotor_marca_descripcion": "marca",
            "automotor_origen": "origen",
            "registro_seccional_provincia": "provincia"}

Path("mercado.db").unlink(missing_ok=True)
con = sqlite3.connect("mercado.db")

for archivo in sorted(Path("datos").rglob("*.csv")):
    df = pd.read_csv(archivo, low_memory=False, usecols=["tramite_tipo", *columnas])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)]
    df = df.drop(columns="tramite_tipo").rename(columns=columnas).fillna("SIN DATO")
    df["es_china"] = df["marca"].isin(chinas).astype(int)
    df["fecha"] = f"{archivo.stem[-6:-2]}-{archivo.stem[-2:]}-01"
    df.to_sql("staging", con, if_exists="append", index=False)

con.executescript(Path("modelo.sql").read_text(encoding="utf-8"))

salida = Path("powerbi")
salida.mkdir(exist_ok=True)
for tabla in ["fact_inscripciones", "dim_fecha", "dim_provincia",
              "dim_marca", "dim_tipo", "dim_origen"]:
    pd.read_sql(f"SELECT * FROM {tabla}", con).to_csv(
        salida / f"{tabla}.csv", index=False, encoding="utf-8-sig")

print(pd.read_sql("""
    SELECT SUM(f.unidades) AS total, SUM(f.unidades * m.es_china) AS chinas
    FROM fact_inscripciones f JOIN dim_marca m USING (id_marca)""", con))
con.close()