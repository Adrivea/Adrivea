"""Genera la ficha MOE en .xlsx, .docx y .html a partir de ficha.json.

Uso: python -I generar_ficha.py <ficha.json> <carpeta_salida>
"""
import html
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt, RGBColor, Cm

COLS = [
    ("fuente", "Fuente"), ("tipo", "Tipo"), ("que_dice", "Qué dice (cita)"),
    ("enlace", "Enlace"), ("fecha", "Fecha"), ("se_abrio", "¿Se abrió?"),
    ("pertinencia", "Pertinencia"), ("por_que", "Por qué me afecta"),
    ("verificacion", "Verificación"),
]
COLS_REV = [("fuente", "Fuente"), ("enlace", "Enlace"), ("se_abrio", "¿Se abrió?"), ("resultado", "Resultado")]
ORDEN = {"Alta": 0, "Media": 1, "Baja": 2}
PIE = "BORRADOR · Revisión humana pendiente antes de publicar o actuar."


def v(d, k):
    x = d.get(k, "")
    return "NO CONSTA" if x in (None, "") else str(x)


def ordenar(hall):
    return sorted(hall, key=lambda h: ORDEN.get(h.get("pertinencia", ""), 3))


def xlsx(f, ruta):
    wb = Workbook()
    head = Font(bold=True, color="FFFFFF")
    fill = PatternFill("solid", fgColor="1F3A5F")
    wrap = Alignment(wrap_text=True, vertical="top")

    def hoja(ws, cols, filas, anchos):
        ws.append([c[1] for c in cols])
        for c in ws[1]:
            c.font, c.fill, c.alignment = head, fill, wrap
        for fila in filas:
            ws.append([v(fila, k) for k, _ in cols])
        for i, w in enumerate(anchos):
            ws.column_dimensions[chr(65 + i)].width = w
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = wrap
                if isinstance(c.value, str) and c.value.startswith("http"):
                    c.hyperlink = c.value
                    c.font = Font(color="1F5FA8", underline="single")
        ws.freeze_panes = "A2"

    ws = wb.active
    ws.title = "Ficha"
    hoja(ws, COLS, ordenar(f.get("hallazgos", [])), [26, 14, 60, 40, 12, 10, 12, 45, 22])
    ws2 = wb.create_sheet("Conclusiones")
    ws2.append(["Sección", "Texto"])
    for c in ws2[1]:
        c.font, c.fill = head, fill
    for s, clave in (("Conclusión (condicional)", "conclusiones"), ("No encontrado", "no_encontrado"), ("Alerta", "alertas")):
        for t in f.get(clave, []) or []:
            ws2.append([s, t])
    ws2.append(["Nota", PIE])
    ws2.column_dimensions["A"].width = 26
    ws2.column_dimensions["B"].width = 110
    for row in ws2.iter_rows(min_row=2):
        for c in row:
            c.alignment = wrap
    if f.get("fuentes_revisadas"):
        hoja(wb.create_sheet("Fuentes revisadas"), COLS_REV, f["fuentes_revisadas"], [40, 60, 10, 40])
    wb.save(ruta)


def docx_(f, ruta):
    d = Document()
    s = d.sections[0]
    s.orientation = WD_ORIENT.LANDSCAPE
    s.page_width, s.page_height = s.page_height, s.page_width
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, m, Cm(1.8))
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10)
    p = d.add_paragraph()
    r = p.add_run("BORRADOR")
    r.bold, r.font.color.rgb = True, RGBColor(0xB0, 0x30, 0x30)
    d.add_heading(f.get("titulo", "Ficha de investigación MOE"), level=1)
    meta = f"Fecha: {v(f, 'fecha')}"
    if f.get("ventana"):
        meta += f" · Ventana revisada: {f['ventana']}"
    d.add_paragraph(meta)

    def tabla(cols, filas):
        t = d.add_table(rows=1, cols=len(cols))
        t.style = "Light Grid Accent 1"
        for i, (_, n) in enumerate(cols):
            t.rows[0].cells[i].text = n
            t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
        for fila in filas:
            cells = t.add_row().cells
            for i, (k, _) in enumerate(cols):
                cells[i].text = v(fila, k)
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs:
                    for rr in pp.runs:
                        rr.font.size = Pt(8.5)

    d.add_heading("Ficha de investigación", level=2)
    if f.get("hallazgos"):
        tabla(COLS, ordenar(f["hallazgos"]))
    else:
        d.add_paragraph("Sin novedades pertinentes en la ventana revisada.")
    for titulo, clave in (("Conclusiones (en condicional)", "conclusiones"), ("Lo que no se encontró", "no_encontrado"), ("Alertas", "alertas")):
        items = f.get(clave) or []
        if items or clave != "alertas":
            d.add_heading(titulo, level=2)
            for t in items or ["Nada que reportar."]:
                d.add_paragraph(t, style="List Number" if clave == "conclusiones" else "List Bullet")
    if f.get("fuentes_revisadas"):
        d.add_heading("Fuentes revisadas en esta corrida", level=2)
        tabla(COLS_REV, f["fuentes_revisadas"])
    d.add_paragraph().add_run(PIE).italic = True
    d.save(ruta)


CSS = """
:root{--bg:#f6f7f9;--panel:#ffffff;--fg:#17202b;--muted:#5b6878;--line:#dde2e8;--accent:#1f4f86;
--alta:#b4372f;--alta-bg:#fbe9e7;--media:#9a6a00;--media-bg:#fdf3dc;--baja:#3d6b4c;--baja-bg:#e6f2ea;
--font-d:"Space Grotesk",system-ui,sans-serif;--font-b:"Inter",system-ui,sans-serif;--font-m:"IBM Plex Mono",ui-monospace,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f141a;--panel:#161d26;--fg:#e6ebf1;--muted:#9aa7b6;--line:#283342;--accent:#7fb0e8;
--alta:#f08b82;--alta-bg:#3a1f1d;--media:#e7bf5c;--media-bg:#352a12;--baja:#8fcca2;--baja-bg:#16301f;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f141a;--panel:#161d26;--fg:#e6ebf1;--muted:#9aa7b6;--line:#283342;--accent:#7fb0e8;
--alta:#f08b82;--alta-bg:#3a1f1d;--media:#e7bf5c;--media-bg:#352a12;--baja:#8fcca2;--baja-bg:#16301f;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font-family:var(--font-b);line-height:1.5}
.wrap{max-width:1180px;margin:0 auto;padding-block:28px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:28px}
header{display:grid;gap:8px}
.eyebrow{font-family:var(--font-m);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.draft{color:var(--alta);font-weight:600}
h1{font-family:var(--font-d);font-size:clamp(24px,4vw,34px);margin:0;text-wrap:balance}
h2{font-family:var(--font-d);font-size:19px;margin:0 0 10px}
.stats{display:flex;flex-wrap:wrap;gap:10px}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:8px 14px;font-variant-numeric:tabular-nums}
.stat b{font-family:var(--font-d);font-size:20px;margin-right:6px}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:6px;background:var(--panel)}
table{border-collapse:collapse;width:100%;min-width:900px;font-size:13px}
th{text-align:left;font-weight:600;color:var(--muted);font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;padding:10px;border-bottom:1px solid var(--line);background:var(--panel);position:sticky;top:0}
td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}
td.cita{font-style:italic;max-width:380px}
a{color:var(--accent);word-break:break-all}
.pill{display:inline-block;font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:99px;white-space:nowrap}
.p-Alta{color:var(--alta);background:var(--alta-bg)}.p-Media{color:var(--media);background:var(--media-bg)}.p-Baja{color:var(--baja);background:var(--baja-bg)}
.no{color:var(--alta);font-weight:600}.medio{color:var(--media);font-size:12px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}
.cols>section{min-width:0}
ol,ul{margin:0;padding-left:20px;display:grid;gap:6px}
details summary{cursor:pointer;font-family:var(--font-d);font-size:17px}
footer{color:var(--muted);font-size:12.5px;border-top:1px solid var(--line);padding-top:14px}
"""


def e(x):
    return html.escape(x)


def html_(f, ruta):
    hall = ordenar(f.get("hallazgos", []))
    n = {k: sum(1 for h in hall if h.get("pertinencia") == k) for k in ORDEN}
    rev = f.get("fuentes_revisadas") or []
    abiertas = sum(1 for r in rev if str(r.get("se_abrio", "")).upper().startswith("S"))

    def celda(h, k):
        val = v(h, k)
        if k == "enlace" and val.startswith("http"):
            return f'<td><a href="{e(val)}" target="_blank" rel="noopener">{e(val)}</a></td>'
        if k == "pertinencia":
            return f'<td><span class="pill p-{e(val)}">{e(val)}</span></td>'
        if k == "se_abrio":
            return f'<td class="{"" if val.upper().startswith("S") else "no"}">{e(val)}</td>'
        if k == "tipo" and "Medio" in val:
            return f'<td class="medio">{e(val)}</td>'
        if k == "que_dice":
            return f'<td class="cita">{e(val)}</td>'
        return f"<td>{e(val)}</td>"

    filas = "".join("<tr>" + "".join(celda(h, k) for k, _ in COLS) + "</tr>" for h in hall)
    cuerpo = (f'<div class="tbl"><table><thead><tr>{"".join(f"<th>{e(c)}</th>" for _, c in COLS)}</tr></thead>'
              f"<tbody>{filas}</tbody></table></div>") if hall else "<p>Sin novedades pertinentes en la ventana revisada.</p>"

    def lista(clave, tag="ul"):
        items = f.get(clave) or ["Nada que reportar."]
        return f"<{tag}>" + "".join(f"<li>{e(str(i))}</li>" for i in items) + f"</{tag}>"

    rev_html = ""
    if rev:
        rf = "".join("<tr>" + "".join(celda(r, k) for k, _ in COLS_REV) + "</tr>" for r in rev)
        rev_html = (f'<details><summary>Todo lo revisado en esta corrida ({len(rev)} páginas, {abiertas} abiertas)</summary>'
                    f'<div class="tbl" style="margin-top:10px"><table><thead><tr>{"".join(f"<th>{e(c)}</th>" for _, c in COLS_REV)}</tr></thead>'
                    f"<tbody>{rf}</tbody></table></div></details>")
    ventana = f" · Ventana {e(f['ventana'])}" if f.get("ventana") else ""
    titulo = f.get("titulo", "Ficha MOE")
    doc = f"""<title>{e(titulo)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@500;700&family=IBM+Plex+Mono&display=swap">
<style>{CSS}</style>
<div class="wrap">
<header>
<div class="eyebrow"><span class="draft">Borrador</span> · Misión de Observación Electoral · {e(v(f, 'fecha'))}{ventana}</div>
<h1>{e(titulo)}</h1>
<div class="stats">
<div class="stat"><b>{len(hall)}</b>hallazgos</div>
<div class="stat"><b>{n['Alta']}</b>pertinencia alta</div>
<div class="stat"><b>{n['Media']}</b>media</div>
<div class="stat"><b>{n['Baja']}</b>baja</div>
{f'<div class="stat"><b>{abiertas}/{len(rev)}</b>páginas abiertas</div>' if rev else ''}
</div>
</header>
<section><h2>Ficha de investigación</h2>{cuerpo}</section>
<div class="cols">
<section><h2>Conclusiones (en condicional)</h2>{lista('conclusiones', 'ol')}</section>
<section><h2>Lo que no se encontró</h2>{lista('no_encontrado')}</section>
{f'<section><h2>Alertas</h2>{lista("alertas")}</section>' if f.get('alertas') else ''}
</div>
{rev_html}
<footer>{e(PIE)} Las filas marcadas «Medio (no oficial)» son señales de prensa pendientes de verificación en fuente oficial.</footer>
</div>
"""
    Path(ruta).write_text(doc, encoding="utf-8")


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    f = json.loads(src.read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    base = out / f"Ficha_MOE_{f.get('fecha', 'sin-fecha')}"
    xlsx(f, f"{base}.xlsx")
    docx_(f, f"{base}.docx")
    html_(f, f"{base}.html")
    print(f"{base}.xlsx\n{base}.docx\n{base}.html")


if __name__ == "__main__":
    main()
