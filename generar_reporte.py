import csv

rows = list(csv.DictReader(open("datos.csv", encoding="utf-8")))
mes = rows[-1]["mes"]
sel = [r for r in rows if r["mes"] == mes]
tb = sum(float(r["presupuesto"]) for r in sel)
ta = sum(float(r["real"]) for r in sel)

out = [f"# Reporte de {mes}", "",
       f"- Presupuesto: ${tb:,.0f}K",
       f"- Real: ${ta:,.0f}K",
       f"- Variación: ${ta-tb:+,.0f}K ({(ta-tb)/tb*100:+.1f}%)", "",
       "| Rubro | Presupuesto | Real | Variación |",
       "|---|---|---|---|"]
for r in sel:
    p, a = float(r["presupuesto"]), float(r["real"])
    out.append(f"| {r['rubro']} | ${p:,.0f}K | ${a:,.0f}K | ${a-p:+,.0f}K |")

open("reporte.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
