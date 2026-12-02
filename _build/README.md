# Saytni yangilash / How to update the site

All site content is generated from Python data. Do not hand-edit index.html, uz.html, ru.html,
publications.bib or Javlon_Davronov_CV.pdf — edit the data and rebuild.

- Publications: `_build/pubs.py`
  - `JOURNALS` — peer-reviewed journal articles (dicts; newest first)
  - `PROCEEDINGS` — peer-reviewed conference proceedings (e.g. AIP)
  - `CERTIFICATES` — software registration certificates (DGU numbers)
  - `ABSTRACTS` — conference abstracts (tuples: authors, title, event, lang)
  - Math in titles is written as `$...$` LaTeX. `lang` is "uz", "ru" or None.
  - `METRICS` — Google Scholar / Scopus / WoS numbers (manual).
- Profile, education, experience texts (EN/UZ/RU): `_build/build_cv.py`
- Printable PDF CV layout: `_build/cvpdf.py`

Rebuild everything (needs python3 and google-chrome for the PDF):

    python3 _build/build_cv.py

Counts (publications, abstracts, Scopus items) are computed automatically from `pubs.py`.

## 3.4-shakl (Word)

`3-4-shakl_Davronov_J_R.docx` is the official list of scientific works (Form 3.4), served as-is for download.
It is NOT generated: when a new work is added to `pubs.py`, also add a row to the matching table of this
Word file (SCOPUS / OAK journals / software certificates / abstracts), keeping its existing formatting.
