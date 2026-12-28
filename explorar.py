import pandas as pd
from pathlib import Path

archivo = next(Path(".").glob("*.csv"))
df = pd.read_csv(archivo, low_memory=False)

print(archivo.name, df.shape)
print(df.columns.tolist())

for col in ["tramite_tipo", "automotor_origen", "automotor_marca_descripcion"]:
    if col in df.columns:
        print(f"\n--- {col} ---")
        print(df[col].value_counts().head(30))