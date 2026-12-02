"""Build the printable English CV (HTML) from the same data as the site, then print it to PDF with headless Chrome."""
import os, re, shutil, subprocess, sys, tempfile
import pubs

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

def entries(rows):
    out = []
    for title, date, where, bullets in rows:
        ul = ("<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>") if bullets else ""
        out.append(f'<div class="e"><div class="row"><b>{title}</b><span>{date}</span></div><div class="where">{where}</div>{ul}</div>')
    return "".join(out)

def pub_li(p, T):
    authors = ", ".join(pubs.name_disp(a) for a in p["authors"])
    sep = " " if strip_tags(authors).endswith(".") else ". "
    doi = f' DOI: {p["doi"]}.' if p["doi"] else ""
    tags = f' [{"; ".join(p["tags"])}]' if p["tags"] else ""
    note = f' {T["in_" + p["lang"]]}' if p["lang"] else ""
    return f'<li>{authors}{sep}“{pubs.math_plain(p["title"])}.” {pubs.venue_html(p)}{doi}{tags}{note}</li>'

def build_html(T, photo_rel):
    NP, NA, NS = pubs.counts()
    M = pubs.METRICS
    prof = " ".join(p.format(NP=NP, NA=NA, NS=NS) for p in T["profile"])
    j = "".join(pub_li(p, T) for p in pubs.JOURNALS)
    c = "".join(pub_li(p, T) for p in pubs.PROCEEDINGS)
    a = "".join(pubs.abstract_html(x, T, plain=True) for x in pubs.ABSTRACTS)
    cert = "".join(pubs.cert_html(x, T) for x in pubs.CERTIFICATES)
    skills = "".join(f"<p><b>{k}:</b> {v}</p>" for k, v in T["skills"])
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Javlon R. Davronov — CV</title>
<style>
@page{{size:A4;margin:16mm 16mm 16mm 16mm}}
body{{font:10.5pt/1.4 "Times New Roman",Times,serif;color:#111;margin:0}}
a{{color:#1f4e79;text-decoration:none}}
.head{{display:flex;justify-content:space-between;gap:16px;align-items:flex-start}}
h1{{font-size:20pt;letter-spacing:.06em;color:#1f4e79;margin:0 0 2px}}
.sub{{font-style:italic;margin:0 0 4px}}
.head p{{margin:1px 0}}
.photo{{width:88px;height:108px;object-fit:cover;object-position:center top}}
h2{{font-size:11pt;letter-spacing:.14em;text-transform:uppercase;color:#1f4e79;border-bottom:1px solid #1f4e79;padding-bottom:2px;margin:14px 0 6px;break-after:avoid}}
h3{{font-size:10.5pt;margin:8px 0 4px;break-after:avoid}}
.e{{margin-bottom:6px;break-inside:avoid}}
.row{{display:flex;justify-content:space-between;gap:12px}}
.where{{font-style:italic}}
ul,ol{{margin:2px 0 4px;padding-left:20px}} li{{margin-bottom:2px}}
p{{margin:2px 0}}
</style></head><body>
<div class="head"><div>
<h1>JAVLON R. DAVRONOV, PhD</h1>
<p class="sub">Acting Associate Professor of Mathematics, Tashkent International University</p>
<p>Tashkent, Uzbekistan • <a href="mailto:javlondavronov77@gmail.com">javlondavronov77@gmail.com</a> • <a href="https://javlondavronov.github.io">javlondavronov.github.io</a></p>
<p>ORCID: <a href="https://orcid.org/0000-0002-5544-6662">0000-0002-5544-6662</a> • Scopus Author ID: <a href="https://www.scopus.com/authid/detail.uri?authorId=58451434500">58451434500</a> • WoS ResearcherID: <a href="https://www.webofscience.com/wos/author/record/LTE-2012-2024">LTE-2012-2024</a></p>
<p>Google Scholar: {M['citations']} citations, h-index {M['h_index']} • Scopus h-index {M['scopus_h']} • WoS h-index {M['wos_h']} • <a href="https://scholar.google.com/citations?user=2yTooQgAAAAJ">Google Scholar profile</a></p>
</div><img class="photo" src="{photo_rel}" alt=""></div>

<h2>Professional Summary</h2><p>{prof}</p>
<h2>Research Interests</h2><ul>{''.join(f'<li>{r}</li>' for r in T['research'])}</ul>
<h2>Education</h2>{entries(T['edu'])}
<h2>Academic Appointments</h2>{entries(T['exp'])}
<h2>Teaching Experience</h2>{''.join(f'<p>{t}</p>' for t in T['teach'])}
<h2>International Academic Mobility &amp; Awards</h2>{entries(T['mob'])}
<h2>Publications</h2>
<h3>Peer-Reviewed Journal Articles</h3><ol>{j}</ol>
<h3>Peer-Reviewed Conference Proceedings</h3><ol>{c}</ol>
<h3>Software Registration Certificates</h3><ol>{cert}</ol>
<h3>Conference Abstracts</h3><ol>{a}</ol>
<h2>Skills</h2>{skills}
<h2>References</h2><p>{T['refs']}</p><p>{T['refs_more']}</p>
</body></html>"""

def build_pdf(T, site_dir, photo="Davronov_J_R.webp"):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        print("WARNING: no Chrome found; PDF CV not rebuilt", file=sys.stderr)
        return False
    src = os.path.join(site_dir, "_build", "cv_print.html")
    with open(src, "w", encoding="utf-8") as f:
        f.write(build_html(T, "../" + photo))
    out = os.path.join(site_dir, "Javlon_Davronov_CV.pdf")
    tmp = out + ".tmp.pdf"
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=15000", f"--print-to-pdf={tmp}", "file://" + os.path.abspath(src)],
                   check=True, capture_output=True, timeout=180)
    os.replace(tmp, out)
    print("wrote Javlon_Davronov_CV.pdf")
    return True
