import pandas as pd

df = pd.read_csv("dnrpa-inscripciones-iniciales-autos-202611.csv", low_memory=False)

tipos = ["INSCRIPCION INICIAL IMPORTADO", "INSCRIPCION INICIAL NACIONAL"]
df = df[df["tramite_tipo"].isin(tipos)]

print("--- TIPOS DE VEHICULO ---")
print(df["automotor_tipo_descripcion"].value_counts().to_string())

print("\n--- MARCAS ---")
print(df["automotor_marca_descripcion"].value_counts().to_string())
