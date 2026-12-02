# Saytni yangilash / How to update the site

## Admin panel (recommended)
Open https://app.pagescms.org, sign in with GitHub, open `JavlonDavronov.github.io`.
Every save is committed to `main`; the workflow `.github/workflows/build.yml` then rebuilds
`index.html`, `uz.html`, `ru.html`, `publications.bib` and `Javlon_Davronov_CV.pdf` (1–2 min).
The panel is configured in `.pages.yml`.

## Where the content lives (edit these, never the generated HTML/PDF/BIB)
- `_content/publications.yml` — journals, proceedings, certificates (DGU), conference abstracts.
  Math in titles as `$...$` LaTeX. `lang`: en / uz / ru. `key` may be left empty (auto).
- `_content/uz.yml`, `_content/en.yml`, `_content/ru.yml` — page texts per language
  (`{NP}`, `{NA}`, `{NS}` in profile text = automatic counts).
- `_content/settings.yml` — email, photo, Form 3.4 file, links, metrics (Scholar/Scopus/WoS, manual).
- `files/` — uploaded media: photo, `3-4-shakl_Davronov_J_R.docx`.

## Code
- `_build/build_cv.py` — builds the three pages (+ PDF unless `--no-pdf`)
- `_build/data.py` — reads `_content/*.yml`
- `_build/pubs.py` — publication rendering, BibTeX
- `_build/cvpdf.py` — printable PDF CV (headless Chrome)

Local rebuild: `pip install pyyaml && python3 _build/build_cv.py`

## 3.4-shakl (Word)
`files/3-4-shakl_Davronov_J_R.docx` is the official list of works (Form 3.4), served as-is.
It is NOT generated: when a new work is added to `publications.yml`, also add a row to the matching
table of this Word file (SCOPUS / OAK journals / software certificates / abstracts), keeping its formatting.
