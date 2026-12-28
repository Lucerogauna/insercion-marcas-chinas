import json
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Marcas chinas en Argentina", layout="wide")
st.title("El avance de las marcas chinas")

# ---------- Datos ----------
df = pd.read_csv("provincia_mes.csv", dtype={"mes": str})
df["provincia"] = df["registro_seccional_provincia"]
df["participacion"] = (df["chinas"] / df["total"] * 100).round(1)

with open("provincias.geojson", encoding="utf-8") as f:
    mapa = json.load(f)

for p in mapa["features"]:
    if p["properties"]["nombre"].startswith("Tierra del Fuego"):
        p["properties"]["nombre"] = "Tierra del Fuego"

# ---------- KPIs: enero a noviembre ----------
def periodo(tabla, anio):
    return tabla[tabla["mes"].isin([f"{anio}{m:02d}" for m in range(1, 12)])]

origen_kpi = pd.read_csv("origen_mes.csv", dtype={"mes": str})
kpi = {}
marcas_kpi = pd.read_csv("marca_mes.csv", dtype={"mes": str})
for anio in (2025, 2026):
    o = periodo(origen_kpi, anio).drop(columns="mes")
    unidades = periodo(marcas_kpi, anio)["cantidad"].sum()
    kpi[anio] = {
        "share": unidades / o.sum().sum() * 100,
        "unidades": unidades,
        "nacional": o["Nacional"].sum() / o.sum().sum() * 100}
act, ant = kpi[2026], kpi[2025]
st.caption("Enero a noviembre 2026, comparado con el mismo período de 2025")
c1, c2, c3 = st.columns(3)
c1.metric("Participación de marcas chinas", f"{act['share']:.1f}%",
          f"{act['share'] - ant['share']:+.1f} pp")
c2.metric("Unidades de marcas chinas", f"{act['unidades']:,.0f}".replace(",", "."),
          f"{act['unidades'] / ant['unidades'] - 1:+.0%}")
c3.metric("Participación de fabricación nacional", f"{act['nacional']:.1f}%",
          f"{act['nacional'] - ant['nacional']:+.1f} pp")
st.divider()

# ---------- Selector de mes ----------
meses = sorted(df["mes"].unique())
mes = st.select_slider("Mes", meses, value=meses[-1],
                       format_func=lambda m: f"{m[4:]}/{m[:4]}")
actual = df[df["mes"] == mes]

st.metric("Participación china en el mes",
          f"{actual['chinas'].sum() / actual['total'].sum():.1%}")

# ---------- Mapa y ranking de provincias ----------
izq, der = st.columns(2)

fig = px.choropleth_map(
    actual, geojson=mapa, locations="provincia",
    featureidkey="properties.nombre", color="participacion",
    range_color=(0, df["participacion"].max()),
    hover_data=["total", "chinas"], color_continuous_scale="Reds",
    map_style="carto-positron", center={"lat": -39, "lon": -64},
    zoom=2.7, height=650)
izq.plotly_chart(fig)

der.subheader("Ranking de provincias (%)")
der.dataframe(
    actual[["provincia", "participacion", "chinas", "total"]]
    .sort_values("participacion", ascending=False),
    hide_index=True, height=600)

# ---------- Marcas del mes ----------
st.subheader("Marcas chinas del mes")
marcas = pd.read_csv("marca_mes.csv", dtype={"mes": str})
top = marcas[marcas["mes"] == mes].nlargest(10, "cantidad")
st.bar_chart(top, x="marca", y="cantidad", horizontal=True, sort="-cantidad")

# ---------- Evolución ----------
st.subheader("Evolución nacional (%)")
evo = df.groupby("mes")[["chinas", "total"]].sum()
evo["participacion"] = (evo["chinas"] / evo["total"] * 100).round(1)
evo.index = pd.to_datetime(evo.index, format="%Y%m")
st.line_chart(evo["participacion"])

# ---------- Competencia ----------
st.header("¿Quién pierde terreno?")
st.caption("Cambio en participación, enero a noviembre 2026 contra 2025 (puntos). "
           "No implica que los compradores se hayan pasado a marcas chinas.")
comp = pd.read_csv("competencia.csv").sort_values("cambio_pp", ascending=False)
comp["grupo"] = comp["marca"].where(comp["marca"] == "MARCAS CHINAS", "Resto")
fig_comp = px.bar(
    comp, x="cambio_pp", y="marca", orientation="h", color="grupo", text="cambio_pp",
    color_discrete_map={"MARCAS CHINAS": "#e63946", "Resto": "#8d99ae"},
    category_orders={"marca": comp["marca"].tolist()},
    labels={"cambio_pp": "Puntos", "marca": ""}, height=500)
fig_comp.update_layout(showlegend=False)
fig_comp.update_traces(textposition="outside", textangle=0, cliponaxis=False)
st.plotly_chart(fig_comp)

# ---------- Origen de fabricación ----------
st.header("¿Cuánto se fabrica en Argentina?")
st.caption("Participación por origen del vehículo (%)")
origen = pd.read_csv("origen_mes.csv", dtype={"mes": str}).set_index("mes")
origen = (origen.div(origen.sum(axis=1), axis=0) * 100).round(1)
origen.index = pd.to_datetime(origen.index, format="%Y%m")
origen = origen.rename(columns={"Protocolo 21": "Importado de Brasil",
                                "Importado": "Importado de otros países"})
fig_origen = px.line(
    origen, markers=True,
    color_discrete_map={"Nacional": "#4ea8de", "Importado de otros países": "#ffb703",
                    "Importado de Brasil": "#8d99ae"},
    labels={"value": "%", "mes": ""})
fig_origen.update_xaxes(fixedrange=True)
fig_origen.update_yaxes(fixedrange=True)
fig_origen.update_layout(legend_title_text="Origen")
st.plotly_chart(fig_origen)