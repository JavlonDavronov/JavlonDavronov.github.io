"""Publication data, HTML rendering (with MathJax math) and BibTeX export."""
import html, re

# Filled from _content/*.yml by data.load().
METRICS = {}
JOURNALS = []
PROCEEDINGS = []
CERTIFICATES = []
ABSTRACTS = []


def math_html(s):
    """$...$ -> MathJax inline delimiters; escape everything else."""
    parts = re.split(r"(\$[^$]+\$)", s)
    out = []
    for p in parts:
        if p.startswith("$") and p.endswith("$") and len(p) > 1:
            out.append("\\(" + html.escape(p[1:-1], quote=False) + "\\)")
        else:
            out.append(html.escape(p.replace("--", "–").replace("'", "’"), quote=False))
    return "".join(out)


def name_disp(a):
    """'Shadimetov, Kh.M.' -> 'Shadimetov Kh.M.', bold for the site owner."""
    n = a.replace(", ", " ")
    return f"<b>{n}</b>" if n.startswith("Davronov") else n


def bold_me(n):
    return f"<b>{n}</b>" if n.startswith("Davronov") else n


def bibtex(p):
    f = [("author", " and ".join(p["authors"])), ("title", "{" + p["title"] + "}")]
    f.append(("booktitle" if p["type"] == "inproceedings" else "journal", p["venue"]))
    f.append(("year", str(p["year"])))
    for k in ("volume", "number", "pages", "doi"):
        if p.get(k):
            f.append((k, p[k]))
    if p.get("lang") == "uz":
        f.append(("language", "uzbek"))
    if p.get("lang") == "ru":
        f.append(("language", "russian"))
    body = ",\n".join(f"  {k:<9} = {{{v}}}" for k, v in f)
    return f"@{p['type']}{{{p['key']},\n{body}\n}}"


def venue_html(p):
    s = f"<em>{html.escape(p['venue'], quote=False)}</em>"
    if p["type"] == "inproceedings":
        s += f", {p['volume']}, {p['pages']} ({p['year']})."
        return s
    if p["volume"] and p["volume"] != str(p["year"]):
        s += f", {p['volume']}"
        if p["number"]:
            s += f"({p['number']})"
        s += f" ({p['year']})"
    elif p["volume"] == str(p["year"]):
        s += f", {p['year']}, Article {p['pages']}."
        return s
    else:
        if p["number"]:
            s += f", No. {p['number']}"
        s += f" ({p['year']})"
    s += f", {p['pages'].replace('--', '–')}."
    return s


def item_html(p, T):
    authors = ", ".join(name_disp(a) for a in p["authors"])
    links = []
    if p["doi"]:
        links.append(f'<a href="https://doi.org/{p["doi"]}" target="_blank" rel="noopener">DOI</a>')
    links.append(f'<button type="button" class="bib" data-key="{p["key"]}">BibTeX</button>')
    tags = "".join(f'<span class="tag">{t}</span>' for t in p["tags"])
    note = f' <span class="muted">{T["in_" + p["lang"]]}</span>' if p["lang"] else ""
    bib = html.escape(bibtex(p), quote=False)
    sep = " " if re.sub(r"<[^>]+>", "", authors).endswith(".") else ". "
    return (f'<li>{authors}{sep}“{math_html(p["title"])}.” {venue_html(p)}{note} {tags}'
            f'<div class="plinks">{" ".join(links)}</div>'
            f'<pre class="bibtex" id="bib-{p["key"]}" hidden>{bib}</pre></li>')


def abstract_html(a, T, plain=False):
    authors, title, event, lang = a
    note = f' <span class="muted">{T["in_" + lang]}</span>' if lang else ""
    names = ", ".join(bold_me(x) for x in authors)
    sep = " " if authors[-1].endswith(".") else ". "
    return f'<li>{names}{sep}“{(math_plain if plain else math_html)(title)}.” {event}{note}</li>'


def section(T):
    j = "".join(item_html(p, T) for p in JOURNALS)
    c = "".join(item_html(p, T) for p in PROCEEDINGS)
    a = "".join(abstract_html(x, T) for x in ABSTRACTS)
    return f"""<section id="publications">
  <h2>{T['h_pubs']}</h2>
  <div class="pubtools">
    <a class="btn" href="publications.bib" download>⬇ {T['bib_all']}</a>
    <a class="btn ghost" href="https://scholar.google.com/citations?user=2yTooQgAAAAJ" target="_blank" rel="noopener">Google Scholar ↗</a>
  </div>
  <h3 class="sub">{T['h_journals']} <span class="count">{len(JOURNALS)}</span></h3>
  <ol class="pubs">{j}</ol>
  <h3 class="sub">{T['h_procs']} <span class="count">{len(PROCEEDINGS)}</span></h3>
  <ol class="pubs">{c}</ol>
  <h3 class="sub">{T['h_certs']} <span class="count">{len(CERTIFICATES)}</span></h3>
  <ol class="pubs">{"".join(cert_html(x, T) for x in CERTIFICATES)}</ol>
  <details>
    <summary>{T['h_abstracts']} ({len(ABSTRACTS)})</summary>
    <ol class="pubs" style="margin-top:12px">{a}</ol>
  </details>
</section>"""


def all_bib():
    return "\n\n".join(bibtex(p) for p in JOURNALS + PROCEEDINGS) + "\n"


SCRIPT = """<script>
document.addEventListener('click', function (e) {
  var b = e.target.closest('button.bib');
  if (!b) return;
  var pre = document.getElementById('bib-' + b.dataset.key);
  pre.hidden = !pre.hidden;
  var txt = pre.textContent;
  try {
    navigator.clipboard.writeText(txt).then(function () {
      var old = b.textContent; b.textContent = b.dataset.copied || '✓';
      setTimeout(function () { b.textContent = old; }, 1500);
    }).catch(function () {});
  } catch (err) {}
});
</script>"""

MATHJAX = """<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']]},chtml:{scale:0.95}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>"""

CSS = """
  h3.sub{font:600 15px/1.3 system-ui,sans-serif;margin:24px 0 10px;color:var(--ink)}
  h3.sub .count{font-weight:500;color:var(--muted);margin-left:4px}
  .pubtools{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:6px;font:14px/1 system-ui,sans-serif}
  .btn{display:inline-block;padding:9px 14px;border-radius:8px;background:var(--accent);color:var(--bg)!important;font:600 14px/1 system-ui,sans-serif}
  .btn:hover{text-decoration:none;opacity:.9}
  .btn.ghost{background:transparent;color:var(--accent)!important;border:1px solid var(--line)}
  .plinks{margin-top:4px;display:flex;gap:10px;align-items:center;font:13px/1 system-ui,sans-serif}
  button.bib{font:13px/1 system-ui,sans-serif;color:var(--accent);background:none;border:1px solid var(--line);border-radius:4px;padding:3px 7px;cursor:pointer}
  button.bib:hover{border-color:var(--accent)}
  pre.bibtex{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:10px 12px;font:12px/1.5 ui-monospace,Menlo,Consolas,monospace;overflow-x:auto;white-space:pre;margin:8px 0 0}
  .cvbtn{margin-top:14px}
"""


def counts():
    """(peer-reviewed publications, conference abstracts, Scopus-indexed items)."""
    peer = JOURNALS + PROCEEDINGS
    return len(peer), len(ABSTRACTS), sum(1 for x in peer if "Scopus" in x["tags"])


def _tex_plain(t):
    t = t.replace("\\sigma", "σ").replace("\\beta", "β")
    t = re.sub(r"\\frac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", r"\1/\2", t)
    for op, tag in (("_", "sub"), ("^", "sup")):
        t = re.sub(r"\%s\{([^{}]*)\}" % op, r"<%s>\1</%s>" % (tag, tag), t)
        t = re.sub(r"\%s(\w)" % op, r"<%s>\1</%s>" % (tag, tag), t)
    return t


def math_plain(s):
    """$...$ -> HTML sub/sup (for the PDF, which must not depend on MathJax)."""
    parts = re.split(r"(\$[^$]+\$)", s)
    out = []
    for p in parts:
        if p.startswith("$") and p.endswith("$") and len(p) > 1:
            out.append(_tex_plain(html.escape(p[1:-1], quote=False)))
        else:
            out.append(html.escape(p.replace("--", "–").replace("'", "’"), quote=False))
    return "".join(out)


def cert_html(c, T):
    names = ", ".join(bold_me(x) for x in c["authors"])
    sep = " " if c["authors"][-1].endswith(".") else ". "
    tr = "" if T["lang"] == "uz" else f' <span class="muted">[{html.escape(c["title_en"], quote=False)}]</span>'
    return (f'<li>{names}{sep}“{html.escape(c["title"], quote=False)}.”{tr} '
            f'{T["cert_label"]} № {c["number"]}, {c["year"]}.</li>')
