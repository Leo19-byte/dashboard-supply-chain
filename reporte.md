import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("datos.csv", encoding="utf-8")))
meses = list(dict.fromkeys(r["mes"] for r in rows))
mes = meses[-1]
sel = [r for r in rows if r["mes"] == mes]
tb = sum(float(r["presupuesto"]) for r in sel)
ta = sum(float(r["real"]) for r in sel)

# Grafico 1: real vs presupuesto por rubro (ultimo mes)
nombres = [r["rubro"] for r in sel]
pres = [float(r["presupuesto"]) for r in sel]
real = [float(r["real"]) for r in sel]
colores = ["#b42318" if a > p else "#0f766e" for a, p in zip(real, pres)]
x = range(len(nombres))
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar([i - 0.2 for i in x], pres, 0.4, label="Presupuesto", color="#c3ccd6")
ax.bar([i + 0.2 for i in x], real, 0.4, label="Real", color=colores)
ax.set_xticks(list(x))
ax.set_xticklabels(nombres)
ax.set_ylabel("Miles de USD")
ax.set_title(f"Real vs. presupuesto por rubro ({mes})")
ax.legend()
fig.tight_layout()
fig.savefig("grafico_rubros.png", dpi=150)
plt.close(fig)

# Grafico 2: tendencia del gasto total
tot_p = [sum(float(r["presupuesto"]) for r in rows if r["mes"] == m) for m in meses]
tot_a = [sum(float(r["real"]) for r in rows if r["mes"] == m) for m in meses]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, tot_p, color="#8a97a6", linewidth=2, label="Presupuesto")
ax.plot(meses, tot_a, color="#1f4e79", linewidth=2, marker="o", label="Real")
ax.set_ylabel("Miles de USD")
ax.set_title("Tendencia del gasto total")
ax.set_xticks(range(len(meses)))
ax.set_xticklabels([m[:3] for m in meses])
ax.legend()
fig.tight_layout()
fig.savefig("grafico_tendencia.png", dpi=150)
plt.close(fig)

out = [f"# Reporte de {mes}", "",
       f"- Presupuesto: ${tb:,.0f}K",
       f"- Real: ${ta:,.0f}K",
       f"- Variación: ${ta-tb:+,.0f}K ({(ta-tb)/tb*100:+.1f}%)", "",
       "![Real vs. presupuesto por rubro](grafico_rubros.png)", "",
       "![Tendencia del gasto total](grafico_tendencia.png)", "",
       "| Rubro | Presupuesto | Real | Variación |",
       "|---|---|---|---|"]
for r in sel:
    p, a = float(r["presupuesto"]), float(r["real"])
    out.append(f"| {r['rubro']} | ${p:,.0f}K | ${a:,.0f}K | ${a-p:+,.0f}K |")

open("reporte.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
