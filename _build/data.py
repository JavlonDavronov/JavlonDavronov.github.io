"""Load site content from _content/*.yml (edited in Pages CMS) into the structures the builders use."""
import os, re, yaml
import pubs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, "_content")

def _y(name):
    with open(os.path.join(C, name), encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

def _s(v):
    return "" if v is None else str(v).strip()

def _rows(items):
    return [(_s(i.get("title")), _s(i.get("date")), _s(i.get("where")), [_s(b) for b in (i.get("bullets") or []) if _s(b)])
            for i in (items or [])]

def _lang(v):
    v = _s(v).lower()
    return v if v in ("uz", "ru") else None

def _pages(v):
    return re.sub(r"\s*[-–—]+\s*", "--", _s(v))

def _bib_author(a):
    """'Davronov J.R.' or 'Davronov, J.R.' -> 'Davronov, J.R.'"""
    a = _s(a)
    if "," in a:
        return re.sub(r"\s*,\s*", ", ", a, count=1)
    parts = a.split(None, 1)
    return f"{parts[0]}, {parts[1]}" if len(parts) == 2 else a

def _short(a):
    """'Davronov, J.R.' -> 'Davronov J.R.'"""
    return _s(a).replace(", ", " ").replace(",", " ")

def _key(p, used):
    k = _s(p.get("key"))
    if not k:
        first = re.sub(r"[^A-Za-z]", "", _bib_author(p["authors"][0]).split(",")[0]) if p["authors"] else "Davronov"
        ven = "".join(w[0] for w in re.findall(r"[A-Za-z]+", p["venue"]) if w[0].isupper())[:6] or "X"
        k = f"{first}{p['year']}{ven}"
    base, n = k, 2
    while k in used:
        k = f"{base}{chr(96 + n)}"; n += 1
    used.add(k)
    return k

def _pub(p, typ, used):
    tags = [_s(t) for t in (p.get("tags") or []) if _s(t)]
    d = dict(type=typ, authors=[_bib_author(a) for a in (p.get("authors") or []) if _s(a)],
             title=_s(p.get("title")), venue=_s(p.get("venue")), year=int(p.get("year") or 0),
             volume=_s(p.get("volume")), number=_s(p.get("number")), pages=_pages(p.get("pages")),
             doi=re.sub(r"^https?://(dx\.)?doi\.org/", "", _s(p.get("doi"))), tags=tags, lang=_lang(p.get("lang")),
             star=any(t in ("Scopus", "WoS") for t in tags), key=_s(p.get("key")))
    d["key"] = _key(d, used)
    return d

def load():
    P = _y("publications.yml")
    used = set()
    pubs.JOURNALS = [_pub(p, "article", used) for p in (P.get("journals") or [])]
    pubs.PROCEEDINGS = [_pub(p, "inproceedings", used) for p in (P.get("proceedings") or [])]
    pubs.CERTIFICATES = [dict(authors=[_short(a) for a in (c.get("authors") or [])], title=_s(c.get("title")),
                              title_en=_s(c.get("title_en")), number=_s(c.get("number")), year=_s(c.get("year")))
                         for c in (P.get("certificates") or [])]
    pubs.ABSTRACTS = [([_short(a) for a in (a.get("authors") or [])], _s(a.get("title")), _s(a.get("event")), _lang(a.get("lang")))
                      for a in (P.get("abstracts") or [])]
    S = _y("settings.yml")
    m = S.get("metrics") or {}
    pubs.METRICS = {k: _s(m.get(k)) for k in ("citations", "h_index", "scopus_h", "wos_h")}
    settings = dict(email=_s(S.get("email")), photo=_s(S.get("photo")).lstrip("/"),
                    form34=_s(S.get("form34")).lstrip("/"),
                    links=[(_s(l.get("label")), _s(l.get("url"))) for l in (S.get("links") or []) if _s(l.get("url"))])
    langs = {}
    for code, fname in (("en", "index.html"), ("uz", "uz.html"), ("ru", "ru.html")):
        Y = _y(f"{code}.yml"); ui = Y.get("ui") or {}
        T = dict(lang=code, file=fname, name=_s(Y.get("name")), role=_s(Y.get("role")), title=_s(Y.get("title")),
                 desc=_s(Y.get("description")), profile=[_s(p) for p in (Y.get("profile") or []) if _s(p)],
                 ids=_s(Y.get("ids_line")), research=[_s(r) for r in (Y.get("research") or []) if _s(r)],
                 edu=_rows(Y.get("education")), exp=_rows(Y.get("experience")),
                 teach=[_s(t) for t in (Y.get("teaching") or []) if _s(t)], mob=_rows(Y.get("mobility")),
                 skills=[(_s(s.get("label")), _s(s.get("text"))) for s in (Y.get("skills") or [])],
                 refs=_s(Y.get("references")), refs_more=_s(Y.get("references_more")), footer=_s(Y.get("footer")))
        for k, v in ui.items():
            T[k] = [_s(x) for x in v] if isinstance(v, list) else _s(v)
        langs[code] = T
    return settings, langs
