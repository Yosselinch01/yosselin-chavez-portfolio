# Caso demostrativo de CRM y retención — datos sintéticos
# Ejecutar: pip install pandas matplotlib && python analisis_crm.py
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("clientes_demo.csv")
df["baja_12m_num"] = df["baja_12m"].map({"Sí": 1, "No": 0})

print("RESUMEN DE CLIENTES")
print(df.groupby("segmento").agg(
    clientes=("cliente_id", "count"),
    tasa_baja=("baja_12m_num", "mean"),
    valor_mensual=("valor_mensual_eur", "sum")
).assign(tasa_baja=lambda x: (x.tasa_baja * 100).round(1)))

print("\nCLIENTES A PRIORIZAR")
print(df[df["riesgo_estimado_pct"] >= 65].sort_values(
    "riesgo_estimado_pct", ascending=False
)[["cliente_id", "segmento", "riesgo_estimado_pct", "satisfaccion_1_5"]].head(20))

df.groupby("segmento")["baja_12m_num"].mean().mul(100).plot(
    kind="bar", title="Tasa de baja por segmento", ylabel="% de bajas"
)
plt.tight_layout()
plt.savefig("tasa_baja_segmento.png", dpi=160)
plt.show()
