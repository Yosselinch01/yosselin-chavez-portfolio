# Dashboard de ventas y rentabilidad — datos sintéticos
import pandas as pd
df = pd.read_csv("ventas_demo.csv", parse_dates=["fecha"])
df["margen_pct"] = 100 * df["margen_eur"] / df["ingresos_eur"]
print("KPIs generales")
print(df[["ingresos_eur","coste_eur","margen_eur","unidades"]].sum().round(2))
print("\nResultados por categoría")
print(df.groupby("categoria").agg(pedidos=("pedido_id","count"),
      ingresos=("ingresos_eur","sum"), margen=("margen_eur","sum")).round(2))
print("\nEvolución mensual")
print(df.groupby(df.fecha.dt.to_period("M"))["ingresos_eur"].sum().round(2))
