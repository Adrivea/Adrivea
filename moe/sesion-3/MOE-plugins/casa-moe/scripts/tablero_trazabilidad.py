"""Tablero de trazabilidad de la casa MOE.
Uso: python tablero_trazabilidad.py bitacora.csv tablero_trazabilidad.html
Lee la bitácora (fecha,persona,area,skill,caso,producto,estado_revision,minutos_ahorrados)
y escribe un tablero HTML de un solo archivo. No inventa datos: solo cuenta lo que hay."""
import csv, sys, html, datetime
from collections import Counter

def barras(cont, color):
    if not cont: return '<p class="vacio">Sin datos</p>'
    m = max(cont.values())
    filas = []
    for k, v in cont.most_common():
        filas.append(f'<div class="fila"><span class="et">{html.escape(k)}</span>'
                     f'<span class="barra" style="width:{max(4, 100*v/m):.0f}%;background:{color}"></span>'
                     f'<span class="v">{v}</span></div>')
    return ''.join(filas)

def main(src, dst):
    with open(src, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    skills = Counter(r['skill'] for r in rows)
    personas = Counter(r['persona'] for r in rows)
    areas = Counter(r['area'] for r in rows)
    semanas = Counter()
    for r in rows:
        try:
            d = datetime.date.fromisoformat(r['fecha'][:10]); semanas[f'Semana {d.isocalendar()[1]}'] += 1
        except ValueError:
            semanas['Fecha no válida'] += 1
    minutos = sum(float(r.get('minutos_ahorrados') or 0) for r in rows)
    pend = [r for r in rows if r['estado_revision'].strip().lower() == 'pendiente']
    casos = len({r['caso'] for r in rows})
    tabla = ''.join(f"<tr><td>{html.escape(r['fecha'])}</td><td>{html.escape(r['persona'])}</td><td>{html.escape(r['skill'])}</td>"
                    f"<td>{html.escape(r['caso'])}</td><td>{html.escape(r['producto'])}</td></tr>" for r in pend) or '<tr><td colspan="5">Nada pendiente</td></tr>'
    out = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tablero de trazabilidad · Casa MOE</title><style>
body{{margin:0;font-family:Arial,sans-serif;background:#F5F2EA;color:#13233F}} main{{max-width:1180px;margin:0 auto;padding:28px 16px}}
h1{{margin:0 0 4px;font-size:30px}} .sub{{color:#4A5568;margin:0 0 22px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-bottom:18px}}
.k{{background:#fff;border-top:6px solid #2F6FB0;border-radius:6px;padding:14px 18px}} .k b{{display:block;font-size:34px}} .k.r{{border-color:#B5402F}} .k.g{{border-color:#2E7D5B}} .k.a{{border-color:#E8A33D}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:14px}} .card{{background:#fff;border-radius:6px;padding:16px 18px}} h2{{font-size:18px;margin:0 0 12px}}
.fila{{display:flex;align-items:center;gap:10px;margin:7px 0;font-size:14px}} .et{{flex:none;width:44%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}} .barra{{height:14px;border-radius:3px}} .v{{font-weight:700}}
table{{width:100%;border-collapse:collapse;font-size:14px}} td,th{{text-align:left;padding:6px;border-bottom:1px solid #E7E1D3}} th{{background:#F3E4E1;color:#B5402F}}
.nota{{margin-top:18px;font-size:13px;color:#4A5568}}</style></head><body><main>
<h1>Tablero de trazabilidad · Casa MOE</h1><p class="sub">Generado el {datetime.date.today().isoformat()} a partir de la bitácora de uso</p>
<div class="kpis"><div class="k">Corridas<b>{len(rows)}</b></div><div class="k a">Personas<b>{len(personas)}</b></div>
<div class="k">Casos<b>{casos}</b></div><div class="k g">Horas liberadas<b>{minutos/60:.1f}</b></div><div class="k r">Pendientes de revisión<b>{len(pend)}</b></div></div>
<div class="grid"><div class="card"><h2>Usos por skill</h2>{barras(skills,'#2F6FB0')}</div>
<div class="card"><h2>Usos por persona</h2>{barras(personas,'#E8A33D')}</div>
<div class="card"><h2>Usos por área</h2>{barras(areas,'#2E7D5B')}</div>
<div class="card"><h2>Usos por semana</h2>{barras(semanas,'#13233F')}</div></div>
<div class="card" style="margin-top:14px"><h2>Productos pendientes de revisión humana</h2><table><tr><th>Fecha</th><th>Persona</th><th>Skill</th><th>Caso</th><th>Producto</th></tr>{tabla}</table></div>
<p class="nota">Datos de uso internos · no contiene información de los casos · todo producto sale en BORRADOR.</p></main></body></html>"""
    with open(dst, 'w', encoding='utf-8') as f: f.write(out)
    print(f'Tablero listo: {dst} ({len(rows)} corridas, {len(pend)} pendientes)')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
