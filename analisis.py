import pandas as pd

df = pd.read_csv("dnrpa-inscripciones-iniciales-autos-202611.csv", low_memory=False)
df = df[df["tramite_tipo"].isin(
    ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"])]

livianos = r"^(?:RURAL|SEDAN|PICK-UP|TODO TERRENO|COUPE|DESCAPOTABLE|CONVERTIBLE|FAMILIAR|FURGON|UTILITARIO)"
df = df[df["automotor_tipo_descripcion"].str.contains(livianos, na=False)].copy()

chinas = ["BYD", "CHERY", "BAIC", "HAVAL", "MG", "LYNK&CO", "FOTON", "JETOUR",
          "LEAPMOTOR", "DFSK", "JAC", "GREAT WALL", "CHANGAN", "GAC", "JMEV",
          "DFAC DONGFENG", "SHINERAY", "KAIYI", "ARCFOX", "DONGFENG", "MAXUS",
          "DEEPAL", "SOUEAST", "KAMA", "FORTHING", "KYC", "LANDKING", "JMC",
          "GEELY", "KARRY", "RELY", "SKYWELL", "BAW", "EXEED", "FARIZON", "FAW", "MAEXTRO", "XIAOMI"]

df["es_china"] = df["automotor_marca_descripcion"].isin(chinas)

print("Total livianos:", len(df))
print(f"Participación china: {df['es_china'].mean():.1%}")

prov = df.groupby("registro_seccional_provincia")["es_china"].agg(
    total="size", chinas="sum", participacion="mean")
prov = prov.sort_values("participacion", ascending=False)
print(prov.to_string())
prov.to_csv("resumen_provincias.csv")

print(df[df["es_china"]]["automotor_marca_descripcion"].value_counts().head(10))