"""Publication data, HTML rendering (with MathJax math) and BibTeX export."""
import html, re

# Google Scholar metrics cannot be fetched automatically; update by hand when they change.
METRICS = dict(citations="59", h_index="4", scopus_h="3", wos_h="2")

# Math is written as $...$ in titles: rendered by MathJax as \( \) in HTML, kept as $ $ in BibTeX.
JOURNALS = [
    dict(key="Shadimetov2024JIA", type="article",
         authors=["Shadimetov, Kh.M.", "Davronov, J.R."],
         title="The discrete analogue of a high-order differential operator and its application to finding coefficients of optimal quadrature formulas",
         venue="Journal of Inequalities and Applications", year=2024, volume="2024", number="", pages="46",
         doi="10.1186/s13660-024-03111-7", tags=["Q1", "Scopus", "WoS"], lang=None, star=True),
    dict(key="Hayotov2024SUBBM", type="article",
         authors=["Hayotov, A.R.", "Babaev, S.S.", "Abduakhadov, A.", "Davronov, J."],
         title="An optimal quadrature formula exact to the exponential function by the phi function method",
         venue="Studia Universitatis Babeș-Bolyai Mathematica", year=2024, volume="69", number="3", pages="651--663",
         doi="10.24193/subbmath.2024.3.11", tags=["Scopus"], lang=None, star=True),
    dict(key="Shadimetov2023UMJ", type="article",
         authors=["Shadimetov, Kh.M.", "Davronov, J.R."],
         title="On an optimal quadrature formula in the sense of Sard in the Sobolev space $L_2^{(2,0)}(0,1)$",
         venue="Uzbek Mathematical Journal", year=2023, volume="67", number="1", pages="120--128",
         doi="10.29229/uzmj.2023-1-16", tags=[], lang=None, star=True),
    dict(key="Davronov2026BSU", type="article",
         authors=["Davronov, J.R."],
         title="The extremal function of the optimal interpolation formula in the $L_2^{(1,0)}(0,1)$ space",
         venue="Scientific Reports of Bukhara State University", year=2026, volume="", number="9", pages="65--69",
         doi="", tags=[], lang="uz"),
    dict(key="Davronov2023PCAM", type="article",
         authors=["Davronov, J.R."],
         title="A discrete analogue of an eighth-order differential operator",
         venue="Problems of Computational and Applied Mathematics", year=2023, volume="", number="2(48)", pages="100--108",
         doi="", tags=[], lang="ru"),
    dict(key="Davronov2022PCAM", type="article",
         authors=["Davronov, J.R."],
         title="On a discrete system of Wiener--Hopf type",
         venue="Problems of Computational and Applied Mathematics", year=2022, volume="", number="5/1(44)", pages="84--92",
         doi="", tags=[], lang="ru"),
    dict(key="Boltaev2022BIM", type="article",
         authors=["Boltaev, A.K.", "Davronov, J.R."],
         title="A discrete analogue of the operator $\\frac{d^4}{dx^4}+1$ and its properties",
         venue="Bulletin of the Institute of Mathematics", year=2022, volume="", number="5", pages="41--49",
         doi="", tags=[], lang=None),
    dict(key="Boltaev2021BIM", type="article",
         authors=["Boltaev, A.K.", "Davronov, J.R."],
         title="Coefficients of the optimal quadrature formula in the sense of Sard in the Sobolev space $L_2^{(1,0)}(0,1)$",
         venue="Bulletin of the Institute of Mathematics", year=2021, volume="", number="5", pages="40--49",
         doi="", tags=[], lang="uz"),
    dict(key="Babaev2020BIM", type="article",
         authors=["Babaev, S.S.", "Mamatova, N.H.", "Davronov, J.R."],
         title="On an optimal interpolation formula in the space $W_{2,\\sigma}^{(1,0)}$",
         venue="Bulletin of the Institute of Mathematics", year=2020, volume="", number="4", pages="1--12",
         doi="", tags=[], lang=None),
    dict(key="Davronov2020VNO", type="article",
         authors=["Davronov, J.R."],
         title="The idea of the Galerkin method",
         venue="Vestnik Nauki i Obrazovaniya", year=2020, volume="", number="", pages="6--9",
         doi="", tags=[], lang="ru"),
]

PROCEEDINGS = [
    dict(key="Shadimetov2024AIP", type="inproceedings",
         authors=["Shadimetov, Kh.M.", "Davronov, J.R."],
         title="Construction of the optimal quadrature formula in the $L_2^{(2,0)}(0,1)$ space by Sobolev's method",
         venue="AIP Conference Proceedings", year=2024, volume="3004", number="", pages="060039",
         doi="10.1063/5.0199831", tags=["Scopus"], lang=None, star=True),
    dict(key="Babaev2024AIP", type="inproceedings",
         authors=["Babaev, S.S.", "Davronov, J.R.", "Mirzakulov, J.", "Mirzaeva, G.", "Amonova, N."],
         title="Constructing basis functions in the $W_2^{(1,0)}$ space for the finite element method for 1D two-point boundary-value problems",
         venue="AIP Conference Proceedings", year=2024, volume="3004", number="", pages="060019",
         doi="10.1063/5.0199590", tags=["Scopus"], lang=None, star=True),
    dict(key="Babaev2023AIP", type="inproceedings",
         authors=["Babaev, S.S.", "Davronov, J.R.", "Abdullaev, A.", "Polvonov, S."],
         title="Optimal interpolation formulas exact for trigonometric functions",
         venue="AIP Conference Proceedings", year=2023, volume="2781", number="", pages="020064",
         doi="10.1063/5.0144754", tags=["Scopus"], lang=None, star=True),
]

# Software registration certificates (Intellectual Property Agency of Uzbekistan, DGU numbers).
# title is the original (Uzbek) title; title_en is an English rendering.
CERTIFICATES = [
    dict(authors=["Shadimetov Kh.M.", "Boltaev A.K.", "Davronov J.R."],
         title="Optimal kvadratur formulaning xatolik funksionali normasiga shartsiz minimum beruvchi koeffitsiyentlarni topish algoritmi",
         title_en="An algorithm for finding the coefficients that give an unconditional minimum to the norm of the error functional of an optimal quadrature formula",
         number="DGU 46017", year=2024),
]

# Conference abstracts: (authors, title, event/details, lang)
ABSTRACTS = [
    (["Boltaev A.K.", "Davronov J.R.", "Abdurakhimov D.I."], "Coefficients of the optimal quadrature formula in the $L_2^{(m,0)}(0,1)$ space",
     "Republican Scientific-Practical Conference “Green Development: Solutions for a Sustainable Future,” Tashkent, Uzbekistan, 16 April 2025, pp. 773–775.", "uz"),
    (["Boltaev A.K.", "Davronov J.R.", "Abdurakhimov D.I."], "The form of the square of the error functional of the optimal quadrature formula in the sense of Sard in the $L_2^{(m,0)}(0,1)$ space",
     "Ibid., Tashkent, Uzbekistan, 16 April 2025, pp. 776–778.", "uz"),
    (["Davronov J.R."], "A discrete analogue of a higher-order differential operator",
     "International Scientific Conference “Modern Problems of Differential Equations and Their Applications,” Part 2, Tashkent, Uzbekistan, 23–25 November 2023, pp. 135–136.", "uz"),
    (["Davronov J.R."], "Properties of a discrete analogue",
     "Abstracts of the VII World Congress of Turkic World Mathematicians (TWMS Congress-2023), p. 414.", None),
    (["Davronov J.R."], "The discrete analogue $D_m[\\beta]$ of the differential operator $\\frac{d^{2m}}{dx^{2m}}+1$",
     "International Scientific and Practical Conference “Actual Problems of Mathematical Modeling and Information Technology,” Nukus, Uzbekistan, 2–3 May 2023, pp. 49–50.", "uz"),
    (["Davronov J.R.", "Alikulov A.B."], "The Riesz element of a quadrature formula in the sense of Sard",
     "Republican Scientific-Practical Conference “Actual Problems of Algebra and Analysis,” Part 1, Termez State University &amp; V.I. Romanovskiy Institute of Mathematics, Termez, Uzbekistan, 18–19 November 2022.", "ru"),
    (["Boltaev A.K.", "Davronov J.R."], "A system for finding the optimal coefficients of quadrature formulas in the Sobolev space",
     "Uzbekistan–Malaysia International Conference “Computational Models and Technologies” (CMT 2022), Tashkent, Uzbekistan, 16–17 September 2022.", "ru"),
    (["Davronov J.R."], "Coefficients of the optimal quadrature formula in the sense of Sard in the space $L_2^{(2,0)}(0,1)$",
     "International Scientific-Practical Conference “Modern Problems of Applied Mathematics and Information Technologies,” Bukhara, Uzbekistan, 11–12 May 2022.", "uz"),
    (["Davronov J.R."], "The extremal function of an optimal quadrature formula",
     "Republican Scientific-Practical Conference “Theoretical Foundations and Applied Problems of Modern Mathematics,” Vol. II, Andijan, Uzbekistan, 28 March 2022, pp. 177–179.", "uz"),
    (["Davronov J.R."], "Properties of the discrete analogue of a differential operator",
     "VII International Scientific Conference “Modern Problems of Applied Mathematics and Information Technologies – Al-Khwarizmi 2021,” Fergana, Uzbekistan, 15–17 November 2021.", None),
    (["Shadimetov Kh.M.", "Davronov J.R."], "The discrete analogue $D_2[\\beta]$ of the differential operator $\\frac{d^4}{dx^4}+1$",
     "Republican Scientific Conference with International Participation “Differential Equations and Related Problems of Analysis,” Bukhara, Uzbekistan, 4–5 November 2021.", "uz"),
    (["Davronov J.R."], "On the solution of the first half of the main problem of the theory of quadrature formulas in the Sobolev space",
     "International Scientific-Practical Conference “Modern Problems of Applied Mathematics and Information Technologies,” Bukhara, Uzbekistan, 15 April 2021, p. 208.", "ru"),
    (["Babaev S.S.", "Davronov J.R."], "An optimal approximation formula in the $W_{2,\\sigma}^{(1,0)}$ space",
     "Republican Online Conference of Young Scientists “Modern Problems of Mathematics and Applied Mathematics,” 21 May 2020.", None),
    (["Babaev S.S.", "Davronov J.R."], "Construction of a discrete analogue of the differential operator $\\frac{d^2}{dx^2}-\\sigma^2$",
     "Republican Online Scientific-Practical Conference “Actual Problems of Mathematics, Physics and Information Technologies,” Bukhara, Uzbekistan, 15 April 2020, p. 155.", "uz"),
    (["Babaev S.S.", "Davronov J.R.", "Khayriev U.N."], "The extremal function of an interpolation formula in the $W_{2,\\sigma}^{(1,0)}$ space",
     "Ibid., Bukhara, Uzbekistan, 15 April 2020, pp. 155–156.", "uz"),
    (["Babaev S.S.", "Mamatova N.H.", "Davronov J.R."], "Approximate solution of boundary-value problems for elliptic differential equations by the Rayleigh–Ritz method",
     "Ibid., Bukhara, Uzbekistan, 15 April 2020, p. 154.", None),
    (["Babaev S.S.", "Davronov J.R."], "An optimal interpolation formula in the $W_{2,\\sigma}^{(1,0)}$ space",
     "Conference “Modern Problems of Differential Equations and Related Branches of Mathematics,” Fergana, Uzbekistan, 12–13 March 2020, pp. 264–265.", None),
    (["Akhmedov D.M.", "Mamatova N.H.", "Davronov J.R."], "Optimization of numerical integration formulas with derivatives in the $L_2^{(m)}(0,1)$ space",
     "Republican Scientific Conference “New Results in Mathematics and Their Applications,” Samarkand State University, Samarkand, Uzbekistan, 14–15 May 2018, p. 132.", "ru"),
]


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
