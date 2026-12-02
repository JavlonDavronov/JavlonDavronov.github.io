"""Generate the trilingual CV site: index.html (EN), uz.html (UZ), ru.html (RU)."""
import sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Default output: the site root, one level above this _build folder.
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = _args[0] if _args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

import pubs
import cvpdf
import data
SETTINGS, _L = data.load()
EMAIL = SETTINGS["email"]
LINKS = SETTINGS["links"]
EN, UZ, RU = _L["en"], _L["uz"], _L["ru"]
LANGS = [("uz", "O‘zbekcha", UZ), ("en", "English", EN), ("ru", "Русский", RU)]

CSS = """
  :root{--bg:#fafaf7;--card:#fff;--ink:#1d2430;--muted:#5c6675;--line:#e6e3dc;--accent:#1f4e79;--accent-soft:#e8eff6}
  @media (prefers-color-scheme:dark){:root{--bg:#14171c;--card:#1b1f26;--ink:#e7e9ed;--muted:#9aa3b1;--line:#2c323c;--accent:#7fb0e0;--accent-soft:#1f2a37}}
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Georgia,"Times New Roman",serif}
  a{color:var(--accent);text-decoration:none} a:hover{text-decoration:underline}
  .wrap{max-width:900px;margin:0 auto;padding:28px 24px 80px}
  .langs{display:flex;justify-content:flex-end;gap:6px;margin-bottom:18px;font:13px/1 system-ui,sans-serif}
  .langs a{padding:7px 12px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--muted)}
  .langs a.on{background:var(--accent);border-color:var(--accent);color:var(--bg);font-weight:600}
  .langs a:hover{text-decoration:none;border-color:var(--accent)}
  header{display:flex;gap:28px;align-items:center;padding-bottom:28px;border-bottom:1px solid var(--line)}
  .avatar{flex:0 0 130px;width:130px;height:130px;border-radius:50%;object-fit:cover;object-position:center top;border:3px solid var(--card);box-shadow:0 0 0 1px var(--line)}
  h1{margin:0;font-size:2.1rem;line-height:1.2}
  .role{margin:6px 0 12px;color:var(--muted);font-size:1.05rem}
  .links{display:flex;flex-wrap:wrap;gap:8px;font:14px/1 system-ui,sans-serif}
  .links a{border:1px solid var(--line);background:var(--card);padding:7px 12px;border-radius:999px}
  .stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:28px 0 8px}
  .stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;text-align:center}
  .stat b{display:block;font:700 1.6rem/1.1 system-ui,sans-serif;color:var(--accent)}
  .stat span{display:block;font:13px/1.35 system-ui,sans-serif;color:var(--muted)}
  nav{position:sticky;top:0;background:var(--bg);z-index:2;margin:24px 0 0;padding:10px 0;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:16px;font:14px/1 system-ui,sans-serif}
  section{margin-top:40px;scroll-margin-top:50px}
  h2{font:700 13px/1 system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:0 0 16px}
  h3{font-size:1rem;margin:0 0 6px}
  .item{display:grid;grid-template-columns:1fr auto;gap:4px 16px;margin-bottom:18px}
  .item .date{font:13px/1.6 system-ui,sans-serif;color:var(--muted);white-space:nowrap}
  .item .where{grid-column:1/-1;color:var(--muted);font-size:.95rem}
  .item ul{grid-column:1/-1;margin:6px 0 0;padding-left:20px}
  ul.plain{padding-left:20px;margin:0}
  ol.pubs{padding-left:22px;margin:0} ol.pubs li{margin-bottom:10px}
  .tag{display:inline-block;font:11px/1 system-ui,sans-serif;padding:4px 7px;border-radius:4px;background:var(--accent-soft);color:var(--accent);margin-left:4px;vertical-align:1px}
  details{margin-top:8px} summary{cursor:pointer;color:var(--accent);font:14px/1.4 system-ui,sans-serif}
  .muted{color:var(--muted)}
  footer{margin-top:56px;padding-top:20px;border-top:1px solid var(--line);color:var(--muted);font:13px/1.5 system-ui,sans-serif}
  @media (max-width:640px){header{flex-direction:column;text-align:center}.links{justify-content:center}.stats{grid-template-columns:repeat(2,1fr)}.item{grid-template-columns:1fr}}
  @media print{nav,.langs{display:none}.wrap{padding:0}}
"""

def items(rows):
    out = []
    for title, date, where, bullets in rows:
        ul = ("<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>") if bullets else ""
        out.append(f'  <div class="item">\n    <h3>{title}</h3><span class="date">{date}</span>\n    <div class="where">{where}</div>{ul}\n  </div>')
    return "\n".join(out)

def page(T):
    NP, NA, NS = pubs.counts()
    alts = "\n".join(f'<link rel="alternate" hreflang="{c}" href="https://javlondavronov.github.io/{d["file"].replace("index.html","")}">' for c, _, d in LANGS)
    ON = ' class="on" aria-current="page"'
    switch = "".join(f'<a href="{d["file"]}" hreflang="{c}" lang="{c}"{ON if d is T else ""}>{label}</a>' for c, label, d in LANGS)
    links = f'<a href="mailto:{EMAIL}">✉ {EMAIL}</a>' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in LINKS)
    stats = "".join(f'<div class="stat"><b>{n}</b><span>{l}</span></div>' for n, l in zip([str(NP), pubs.METRICS["citations"], pubs.METRICS["h_index"], str(NA)], T["stats"]))
    ids_ = ["about", "research", "education", "experience", "teaching", "publications", "skills"]
    nav = "".join(f'<a href="#{i}">{l}</a>' for i, l in zip(ids_, T["nav"]))
    skills = "<br>\n     ".join(f"<b>{k}:</b> {v}" for k, v in T["skills"])
    return f"""<!DOCTYPE html>
<html lang="{T['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{T['title']}</title>
<meta name="description" content="{T['desc']}">
{alts}
<style>{CSS}{pubs.CSS}</style>
{pubs.MATHJAX}
</head>
<body>
<div class="wrap">

<div class="langs">{switch}</div>

<header>
  <img class="avatar" src="{SETTINGS['photo']}" alt="{T['name']}">
  <div>
    <h1>{T['name']}</h1>
    <p class="role">{T['role']}</p>
    <div class="links">{links}</div>
    <div class="cvbtn"><a class="btn" href="Javlon_Davronov_CV.pdf" download>⬇ {T['cv_pdf']}</a> <a class="btn ghost" href="{SETTINGS['form34']}" download>⬇ {T['form34']}</a></div>
  </div>
</header>

<div class="stats">{stats}</div>

<nav>{nav}</nav>

<section id="about">
  <h2>{T['h_profile']}</h2>
  {''.join(f'<p>{p.format(NP=NP, NA=NA, NS=NS)}</p>' for p in T['profile'])}
  <p class="muted">{T['ids']}<br>
  ORCID <a href="https://orcid.org/0000-0002-5544-6662" target="_blank" rel="noopener">0000-0002-5544-6662</a> · Web of Science ResearcherID <a href="https://www.webofscience.com/wos/author/record/LTE-2012-2024" target="_blank" rel="noopener">LTE-2012-2024</a></p>
</section>

<section id="research">
  <h2>{T['h_research']}</h2>
  <ul class="plain">{''.join(f'<li>{r}</li>' for r in T['research'])}</ul>
</section>

<section id="education">
  <h2>{T['h_edu']}</h2>
{items(T['edu'])}
</section>

<section id="experience">
  <h2>{T['h_exp']}</h2>
{items(T['exp'])}
</section>

<section id="teaching">
  <h2>{T['h_teach']}</h2>
  {''.join(f'<p>{t}</p>' for t in T['teach'])}
</section>

<section>
  <h2>{T['h_mob']}</h2>
{items(T['mob'])}
</section>

{pubs.section(T)}

<section id="skills">
  <h2>{T['h_skills']}</h2>
  <p>{skills}</p>
</section>

<section>
  <h2>{T['h_refs']}</h2>
  <p>{T['refs']}<br>
  <span class="muted">{T['refs_more']}</span></p>
</section>

<footer>{T['footer']}</footer>
</div>
{pubs.SCRIPT.replace("b.dataset.copied || '✓'", repr(T["copied"]))}
</body>
</html>
"""

for _, _, T in LANGS:
    with open(os.path.join(OUT, T["file"]), "w", encoding="utf-8") as f:
        f.write(page(T))
    print("wrote", T["file"])
open(os.path.join(OUT,"publications.bib"),"w",encoding="utf-8").write(pubs.all_bib())
print("wrote publications.bib")
if "--no-pdf" not in sys.argv:
    cvpdf.build_pdf(EN, OUT, SETTINGS["photo"])
