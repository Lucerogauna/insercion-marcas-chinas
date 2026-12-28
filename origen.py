import pandas as pd
from pathlib import Path

codigo = Path("analisis.py").read_text(encoding="utf-8")
exec(codigo[codigo.index("livianos ="):codigo.index('df = df[df["automotor_tipo')])

partes = []
for archivo in sorted(Path("datos").rglob("*.csv")):
    df = pd.read_csv(archivo, low_memory=False, usecols=[
        "tramite_tipo", "automotor_tipo_descripcion", "automotor_origen"])
    df = df[df["tramite_tipo"].isin(
        ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]
    df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)]
    partes.append(pd.DataFrame({"mes": archivo.stem[-6:], "origen": df["automotor_origen"]}))

datos = pd.concat(partes)
pd.crosstab(datos["mes"], datos["origen"]).to_csv("origen_mes.csv")

ytd = datos[datos["mes"].str[4:] != "12"].copy()
ytd["anio"] = ytd["mes"].str[:4]
unidades = pd.crosstab(ytd["origen"], ytd["anio"])

print("--- Unidades, enero a noviembre ---")
print(unidades.to_string())
print("\n--- Participacion (%) ---")
print((unidades / unidades.sum() * 100).round(1).to_string())