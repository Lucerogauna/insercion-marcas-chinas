import pandas as pd
from pathlib import Path

codigo = Path("analisis.py").read_text(encoding="utf-8")
exec(codigo[codigo.index("livianos ="):codigo.index('df = df[df["automotor_tipo')])
exec(codigo[codigo.index("chinas = ["):codigo.index('df["es_china"]')])

partes = []
for archivo in sorted(Path("datos").rglob("*.csv")):
    mes = archivo.stem[-6:]
    if mes[4:] == "12":
        continue  # solo enero a noviembre
    df = pd.read_csv(archivo, low_memory=False, usecols=[
        "tramite_tipo", "automotor_tipo_descripcion", "automotor_marca_descripcion"])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)]
    partes.append(pd.DataFrame({"anio": mes[:4], "marca": df["automotor_marca_descripcion"]}))

datos = pd.concat(partes)
datos.loc[datos["marca"].isin(chinas), "marca"] = "MARCAS CHINAS"

unidades = pd.crosstab(datos["marca"], datos["anio"])
share = unidades / unidades.sum() * 100

res = pd.DataFrame({
    "unid_2025": unidades["2025"], "unid_2026": unidades["2026"],
    "share_2025": share["2025"], "share_2026": share["2026"]})
res["cambio_pp"] = res["share_2026"] - res["share_2025"]
res = res[(res["share_2025"] >= 1) | (res["share_2026"] >= 1)]
res = res.sort_values("cambio_pp").round(1)

print(res.to_string())
res.to_csv("competencia.csv")