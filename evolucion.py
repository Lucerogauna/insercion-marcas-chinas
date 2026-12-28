import pandas as pd
from pathlib import Path

# Usa la misma lista y el mismo filtro que analisis.py
codigo = Path("analisis.py").read_text(encoding="utf-8")
inicio = codigo.index("livianos =")
fin = codigo.index('df = df[df["automotor_tipo')
exec(codigo[inicio:fin])
exec(codigo[codigo.index("chinas = ["):codigo.index('df["es_china"]')])

partes = []
for archivo in sorted(Path("datos").rglob("*.csv")):
    df = pd.read_csv(archivo, low_memory=False, usecols=[
        "tramite_tipo", "automotor_tipo_descripcion", "automotor_marca_descripcion"])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)]
    es_china = df["automotor_marca_descripcion"].isin(chinas)
    partes.append({"mes": archivo.stem[-6:], "total": len(df), "chinas": es_china.sum()})

res = pd.DataFrame(partes).sort_values("mes")
res["participacion"] = (res["chinas"] / res["total"] * 100).round(1)
print(res.to_string(index=False))
res.to_csv("resumen_mensual.csv", index=False)
filas = []
for archivo in sorted(Path("datos").rglob("*.csv")):
    df = pd.read_csv(archivo, low_memory=False, usecols=[
        "tramite_tipo", "automotor_tipo_descripcion",
        "automotor_marca_descripcion", "registro_seccional_provincia"])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)].copy()
    df["es_china"] = df["automotor_marca_descripcion"].isin(chinas)
    g = df.groupby("registro_seccional_provincia")["es_china"].agg(total="size", chinas="sum")
    g["mes"] = archivo.stem[-6:]
    filas.append(g.reset_index())

pd.concat(filas).to_csv("provincia_mes.csv", index=False)
print("Listo: provincia_mes.csv")

filas = []
for archivo in sorted(Path("datos").rglob("*.csv")):
    df = pd.read_csv(archivo, low_memory=False, usecols=[
        "tramite_tipo", "automotor_tipo_descripcion", "automotor_marca_descripcion"])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)]
    g = df["automotor_marca_descripcion"].value_counts().rename_axis("marca").reset_index(name="cantidad")
    g["mes"] = archivo.stem[-6:]
    filas.append(g)

marcas = pd.concat(filas)
marcas[marcas["marca"].isin(chinas)].to_csv("marca_mes.csv", index=False)
print("Otras marcas:", sorted(set(marcas["marca"]) - set(chinas)))