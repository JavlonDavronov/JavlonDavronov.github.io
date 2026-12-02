"""Generate the trilingual CV site: index.html (EN), uz.html (UZ), ru.html (RU)."""
import sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Default output: the site root, one level above this _build folder.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EMAIL = "javlondavronov77@gmail.com"
LINKS = [
    ("ORCID", "https://orcid.org/0000-0002-5544-6662"),
    ("Scopus", "https://www.scopus.com/authid/detail.uri?authorId=58451434500"),
    ("Web of Science", "https://www.webofscience.com/wos/author/record/LTE-2012-2024"),
    ("Google Scholar", "https://scholar.google.com/citations?user=2yTooQgAAAAJ"),
    ("GitHub", "https://github.com/JavlonDavronov"),
]

L2 = lambda a, b: f"L<sub>2</sub><sup>({a},{b})</sup>(0,1)"
W21 = "W<sub>2</sub><sup>(1,0)</sup>"
W2s = "W<sub>2,σ</sub><sup>(1,0)</sup>"
ME = "<b>Davronov J.R.</b>"

def doi(d):
    return f'<a href="https://doi.org/{d}" target="_blank" rel="noopener">DOI</a>'

def tags(*t):
    return "".join(f'<span class="tag">{x}</span>' for x in t)

import pubs
import cvpdf

EN = dict(
    lang="en", file="index.html",
    h_certs="Software registration certificates", cert_label="Certificate of official registration of a computer program", form34="Form 3.4 — list of scientific works (Word)",
    bib_all="Download all (BibTeX)", h_journals="Journal articles", h_procs="Conference proceedings (Scopus)", h_abstracts="Conference abstracts", cv_pdf="Download CV (PDF)", copied="Copied ✓",
    title="Javlon R. Davronov, PhD — Mathematician",
    desc="Javlon R. Davronov, PhD — Acting Associate Professor of Mathematics, Tashkent International University. Optimal quadrature and interpolation formulas.",
    name="Javlon R. Davronov, PhD",
    role="Acting Associate Professor of Mathematics · Tashkent International University<br>Tashkent, Uzbekistan",
    stats=["peer-reviewed publications", "Google Scholar citations", "h-index (Google Scholar)", "conference contributions"],
    nav=["About", "Research", "Education", "Experience", "Teaching", "Publications", "Skills"],
    h_profile="Profile", h_research="Research Interests", h_edu="Education", h_exp="Academic Appointments",
    h_teach="Teaching", h_mob="International Mobility &amp; Awards", h_pubs="Publications",
    h_skills="Skills &amp; Languages", h_refs="References",
    profile=[
        "Computational mathematician (PhD, 2025) specializing in the theory of optimal quadrature and interpolation formulas in Sobolev and Hilbert spaces. Author of {NP} peer-reviewed publications — including a Q1 article in the <em>Journal of Inequalities and Applications</em> and {NS} Scopus-indexed papers — and {NA} conference contributions. Developed a constructive framework of discrete analogues of high-order differential operators that yields explicit optimal quadrature coefficients.",
        "Currently Acting Associate Professor at Tashkent International University, designing undergraduate mathematics courses and LaTeX-based teaching materials. Recipient of the Academician T.A. Sarymsakov Scholarship (2024) and an Orhun Exchange Program academic staff mobility (Istanbul Ticaret University, Türkiye, 2025).",
    ],
    ids="Scopus h-index 3 · Web of Science h-index 2 · Scopus Author ID 58451434500",
    research=[
        "Optimal quadrature and interpolation formulas in Sobolev and Hilbert spaces (Sobolev’s method, Sard’s problem)",
        "Discrete analogues of high-order differential operators and their applications",
        "Approximate computation of fractional-order integrals",
        "Fourier integrals and mathematical foundations of computed tomography",
        "Functional-analytic methods in numerical analysis; Hilbert space theory",
    ],
    edu=[
        ("PhD in Physical and Mathematical Sciences", "2025",
         "Computational and Discrete Mathematics (01.01.03) · National University of Uzbekistan, Tashkent · conferred 24 September 2025",
         ["Dissertation: “Optimal Algorithms of Approximate Integration Exact for the Fundamental Solution of Higher-Order Differential Operators”",
          "Doctoral research at V.I. Romanovskiy Institute of Mathematics, Academy of Sciences of Uzbekistan (2022–2024)",
          "Advisor: Prof. Kh.M. Shadimetov"]),
        ("MSc in Mathematics", "2018 – 2020", "Bukhara State University, Bukhara, Uzbekistan", []),
        ("BSc in Mathematics", "2014 – 2018", "Bukhara State University, Bukhara, Uzbekistan", []),
    ],
    exp=[
        ("Acting Associate Professor", "Feb 2025 – Present",
         "Department of Exact Sciences and Digital Technologies, Tashkent International University",
         ["Teach six undergraduate courses: Calculus I &amp; II, Linear Algebra, Discrete Structures, Differential Equations, and Mathematics for Economists.",
          "Design syllabi, lecture notes, and problem sets in LaTeX."]),
        ("Lecturer", "2024 – Feb 2025", "Department of Exact Sciences and Digital Technologies, Tashkent International University", []),
        ("Doctoral Researcher (PhD Candidate)", "2022 – 2024", "V.I. Romanovskiy Institute of Mathematics, Academy of Sciences of Uzbekistan",
         ["Developed discrete analogues of high-order differential operators and applied them to construct optimal quadrature formulas (<em>Journal of Inequalities and Applications</em>, Q1).",
          "Performed symbolic and numerical computations in Maple to derive and verify optimal coefficients."]),
        ("Research Intern", "2021 – 2022", "V.I. Romanovskiy Institute of Mathematics, Academy of Sciences of Uzbekistan", []),
        ("Instructor", "2020", "Bukhara State University, Bukhara, Uzbekistan", []),
    ],
    teach=[
        "<b>Tashkent International University</b> (2024 – present): Calculus I; Calculus II; Linear Algebra; Discrete Structures; Differential Equations; Mathematics for Economists",
        "<b>Bukhara State University</b> (2020): Mathematical Analysis; Linear Algebra",
    ],
    mob=[
        ("Orhun Exchange Program — Academic Staff Mobility", "2–9 Nov 2025", "Istanbul Ticaret University, Istanbul, Türkiye",
         ["Co-delivered a 6-hour professional development seminar for university faculty as visiting academic staff."]),
        ("Academician T.A. Sarymsakov Scholarship — Winner", "Jan 2024",
         "Foundation for the Support of Mathematics Science and Education, V.I. Romanovskiy Institute of Mathematics", []),
    ],
    in_uz="(In Uzbek)", in_ru="(In Russian)",
    skills=[("Computational", "Maple (symbolic and numerical computation, verification of optimal coefficients)"),
            ("Scientific typesetting", "LaTeX (research papers, course materials)"),
            ("Languages", "Uzbek (native) · English (intermediate; academic reading and writing) · Turkish (intermediate)")],
    refs="Prof. Kh.M. Shadimetov — Doctoral Advisor, V.I. Romanovskiy Institute of Mathematics",
    refs_more="Additional references available upon request.",
    footer="© 2026 Javlon R. Davronov · Last updated December 2026",
)

UZ = dict(
    lang="uz", file="uz.html",
    h_certs="Dasturiy guvohnomalar", cert_label="EHM uchun dasturning rasmiy ro‘yxatdan o‘tkazilganligi to‘g‘risidagi guvohnoma", form34="3.4-shakl — ilmiy ishlar ro‘yxati (Word)",
    bib_all="Hammasini yuklab olish (BibTeX)", h_journals="Jurnal maqolalari", h_procs="Konferensiya materiallari (Scopus)", h_abstracts="Konferensiya tezislari", cv_pdf="CV’ni yuklab olish (PDF)", copied="Nusxalandi ✓",
    title="Javlon R. Davronov, PhD — Matematik",
    desc="Javlon R. Davronov, PhD — Toshkent xalqaro universiteti matematika dotsenti v.b. Optimal kvadratur va interpolyatsion formulalar.",
    name="Javlon R. Davronov, PhD",
    role="Matematika dotsenti v.b. · Toshkent xalqaro universiteti<br>Toshkent, O‘zbekiston",
    stats=["taqrizli ilmiy maqola", "Google Scholar iqtiboslari", "h-indeks (Google Scholar)", "konferensiya tezislari"],
    nav=["Men haqimda", "Tadqiqot", "Ta’lim", "Tajriba", "O‘qitish", "Nashrlar", "Ko‘nikmalar"],
    h_profile="Profil", h_research="Ilmiy qiziqishlar", h_edu="Ta’lim", h_exp="Ish tajribasi",
    h_teach="O‘qitish", h_mob="Xalqaro akademik mobillik va mukofotlar", h_pubs="Nashrlar",
    h_skills="Ko‘nikmalar va tillar", h_refs="Tavsiyanomalar",
    profile=[
        "Sobolev va Hilbert fazolarida optimal kvadratur va interpolyatsion formulalar nazariyasi bo‘yicha ixtisoslashgan hisoblash matematigi (PhD, 2025). {NP} ta taqrizli ilmiy maqola muallifi — jumladan, <em>Journal of Inequalities and Applications</em> (Q1) jurnalidagi maqola va Scopus bazasidagi {NS} ta maqola — hamda {NA} ta konferensiya tezisi muallifi. Yuqori tartibli differensial operatorlarning diskret analoglarini qurishning konstruktiv usulini ishlab chiqqan; bu usul optimal kvadratur formulalar koeffitsiyentlarini oshkor ko‘rinishda topish imkonini beradi.",
        "Hozirda Toshkent xalqaro universitetida dotsent vazifasini bajaruvchi: bakalavriat uchun matematika kurslari va LaTeX asosidagi o‘quv materiallarini ishlab chiqadi. Akademik T.A. Sarimsoqov nomidagi stipendiya (2024) sohibi va Orhun almashinuv dasturi doirasida akademik mobillik ishtirokchisi (Istanbul Ticaret universiteti, Turkiya, 2025).",
    ],
    ids="Scopus h-indeks 3 · Web of Science h-indeks 2 · Scopus Author ID 58451434500",
    research=[
        "Sobolev va Hilbert fazolarida optimal kvadratur va interpolyatsion formulalar (Sobolev usuli, Sard masalasi)",
        "Yuqori tartibli differensial operatorlarning diskret analoglari va ularning tatbiqlari",
        "Kasr tartibli integrallarni taqribiy hisoblash",
        "Furye integrallari va kompyuter tomografiyasining matematik asoslari",
        "Sonli tahlilda funksional-analitik usullar; Hilbert fazolari nazariyasi",
    ],
    edu=[
        ("Fizika-matematika fanlari bo‘yicha falsafa doktori (PhD)", "2025",
         "Hisoblash va diskret matematika (01.01.03) · O‘zbekiston Milliy universiteti, Toshkent · daraja 2025-yil 24-sentabrda berilgan",
         ["Dissertatsiya: “Yuqori tartibli differensial operatorlarning fundamental yechimi uchun aniq bo‘lgan taqribiy integrallashning optimal algoritmlari”",
          "Doktorlik tadqiqoti: O‘zbekiston Fanlar akademiyasi V.I. Romanovskiy nomidagi Matematika instituti (2022–2024)",
          "Ilmiy rahbar: prof. X.M. Shadimetov"]),
        ("Matematika magistri", "2018 – 2020", "Buxoro davlat universiteti, Buxoro, O‘zbekiston", []),
        ("Matematika bakalavri", "2014 – 2018", "Buxoro davlat universiteti, Buxoro, O‘zbekiston", []),
    ],
    exp=[
        ("Dotsent v.b.", "2025-yil fevral – hozirgacha",
         "Aniq fanlar va raqamli texnologiyalar kafedrasi, Toshkent xalqaro universiteti",
         ["Bakalavriatda oltita fandan dars beradi: Calculus I va II, Chiziqli algebra, Diskret tuzilmalar, Differensial tenglamalar, Iqtisodchilar uchun matematika.",
          "Fan dasturlari, ma’ruza matnlari va masalalar to‘plamlarini LaTeX’da tayyorlaydi."]),
        ("O‘qituvchi", "2024 – 2025-yil fevral", "Aniq fanlar va raqamli texnologiyalar kafedrasi, Toshkent xalqaro universiteti", []),
        ("Tayanch doktorant (PhD)", "2022 – 2024", "O‘zbekiston Fanlar akademiyasi V.I. Romanovskiy nomidagi Matematika instituti",
         ["Yuqori tartibli differensial operatorlarning diskret analoglarini qurdi va ularni optimal kvadratur formulalar qurishga tatbiq etdi (<em>Journal of Inequalities and Applications</em>, Q1).",
          "Optimal koeffitsiyentlarni topish va tekshirish uchun Maple’da simvolik va sonli hisoblashlar bajardi."]),
        ("Stajyor-tadqiqotchi", "2021 – 2022", "O‘zbekiston Fanlar akademiyasi V.I. Romanovskiy nomidagi Matematika instituti", []),
        ("O‘qituvchi", "2020", "Buxoro davlat universiteti, Buxoro, O‘zbekiston", []),
    ],
    teach=[
        "<b>Toshkent xalqaro universiteti</b> (2024 – hozirgacha): Calculus I; Calculus II; Chiziqli algebra; Diskret tuzilmalar; Differensial tenglamalar; Iqtisodchilar uchun matematika",
        "<b>Buxoro davlat universiteti</b> (2020): Matematik analiz; Chiziqli algebra",
    ],
    mob=[
        ("Orhun almashinuv dasturi — professor-o‘qituvchilar mobilligi", "2025-yil 2–9-noyabr", "Istanbul Ticaret universiteti, Istanbul, Turkiya",
         ["Tashrif buyurgan o‘qituvchi sifatida universitet professor-o‘qituvchilari uchun 6 soatlik malaka oshirish seminarini hamkorlikda o‘tkazdi."]),
        ("Akademik T.A. Sarimsoqov nomidagi stipendiya — g‘olib", "2024-yil yanvar",
         "Matematika fani va ta’limini qo‘llab-quvvatlash jamg‘armasi, V.I. Romanovskiy nomidagi Matematika instituti", []),
    ],
    in_uz="(o‘zbek tilida)", in_ru="(rus tilida)",
    skills=[("Hisoblash", "Maple (simvolik va sonli hisoblashlar, optimal koeffitsiyentlarni tekshirish)"),
            ("Ilmiy matn terish", "LaTeX (ilmiy maqolalar, o‘quv materiallari)"),
            ("Tillar", "O‘zbek (ona tili) · Ingliz (o‘rta daraja; akademik o‘qish va yozish) · Turk (o‘rta daraja)")],
    refs="Prof. X.M. Shadimetov — ilmiy rahbar, V.I. Romanovskiy nomidagi Matematika instituti",
    refs_more="Qo‘shimcha tavsiyanomalar so‘rov bo‘yicha taqdim etiladi.",
    footer="© 2026 Javlon R. Davronov · Oxirgi yangilanish: 2026-yil dekabr",
)

RU = dict(
    lang="ru", file="ru.html",
    h_certs="Свидетельства о регистрации программ", cert_label="Свидетельство об официальной регистрации программы для ЭВМ", form34="Форма 3.4 — список научных трудов (Word)",
    bib_all="Скачать всё (BibTeX)", h_journals="Статьи в журналах", h_procs="Труды конференций (Scopus)", h_abstracts="Тезисы конференций", cv_pdf="Скачать CV (PDF)", copied="Скопировано ✓",
    title="Жавлон Р. Давронов, PhD — математик",
    desc="Жавлон Р. Давронов, PhD — и.о. доцента математики, Ташкентский международный университет. Оптимальные квадратурные и интерполяционные формулы.",
    name="Жавлон Р. Давронов, PhD",
    role="И.о. доцента математики · Ташкентский международный университет<br>Ташкент, Узбекистан",
    stats=["рецензируемых публикаций", "цитирований в Google Scholar", "индекс Хирша (Google Scholar)", "тезисов конференций"],
    nav=["Обо мне", "Исследования", "Образование", "Опыт", "Преподавание", "Публикации", "Навыки"],
    h_profile="Профиль", h_research="Научные интересы", h_edu="Образование", h_exp="Профессиональный опыт",
    h_teach="Преподавание", h_mob="Международная мобильность и награды", h_pubs="Публикации",
    h_skills="Навыки и языки", h_refs="Рекомендации",
    profile=[
        "Специалист в области вычислительной математики (PhD, 2025), занимающийся теорией оптимальных квадратурных и интерполяционных формул в пространствах Соболева и Гильберта. Автор {NP} рецензируемых публикаций — в том числе статьи в журнале <em>Journal of Inequalities and Applications</em> (Q1) и статей, индексируемых в Scopus (всего {NS}), — а также {NA} тезисов конференций. Разработал конструктивный метод построения дискретных аналогов дифференциальных операторов высокого порядка, позволяющий находить коэффициенты оптимальных квадратурных формул в явном виде.",
        "В настоящее время — исполняющий обязанности доцента Ташкентского международного университета: разрабатывает курсы математики для бакалавриата и учебные материалы в LaTeX. Стипендиат имени академика Т.А. Сарымсакова (2024), участник академической мобильности по программе обмена Orhun (Istanbul Ticaret University, Турция, 2025).",
    ],
    ids="Индекс Хирша Scopus 3 · Web of Science 2 · Scopus Author ID 58451434500",
    research=[
        "Оптимальные квадратурные и интерполяционные формулы в пространствах Соболева и Гильберта (метод Соболева, задача Сарда)",
        "Дискретные аналоги дифференциальных операторов высокого порядка и их приложения",
        "Приближённое вычисление интегралов дробного порядка",
        "Интегралы Фурье и математические основы компьютерной томографии",
        "Функционально-аналитические методы в численном анализе; теория гильбертовых пространств",
    ],
    edu=[
        ("Доктор философии (PhD) по физико-математическим наукам", "2025",
         "Вычислительная и дискретная математика (01.01.03) · Национальный университет Узбекистана, Ташкент · степень присуждена 24 сентября 2025 г.",
         ["Диссертация: «Оптимальные алгоритмы приближённого интегрирования, точные для фундаментального решения дифференциальных операторов высокого порядка»",
          "Докторантура: Институт математики имени В.И. Романовского АН Республики Узбекистан (2022–2024)",
          "Научный руководитель: проф. Х.М. Шадиметов"]),
        ("Магистр математики", "2018 – 2020", "Бухарский государственный университет, Бухара, Узбекистан", []),
        ("Бакалавр математики", "2014 – 2018", "Бухарский государственный университет, Бухара, Узбекистан", []),
    ],
    exp=[
        ("И.о. доцента", "февр. 2025 – н.в.",
         "Кафедра точных наук и цифровых технологий, Ташкентский международный университет",
         ["Ведёт шесть дисциплин бакалавриата: Calculus I и II, линейная алгебра, дискретные структуры, дифференциальные уравнения, математика для экономистов.",
          "Разрабатывает рабочие программы, конспекты лекций и сборники задач в LaTeX."]),
        ("Преподаватель", "2024 – февр. 2025", "Кафедра точных наук и цифровых технологий, Ташкентский международный университет", []),
        ("Базовый докторант (PhD)", "2022 – 2024", "Институт математики имени В.И. Романовского АН Республики Узбекистан",
         ["Построил дискретные аналоги дифференциальных операторов высокого порядка и применил их к построению оптимальных квадратурных формул (<em>Journal of Inequalities and Applications</em>, Q1).",
          "Выполнял символьные и численные расчёты в Maple для нахождения и проверки оптимальных коэффициентов."]),
        ("Стажёр-исследователь", "2021 – 2022", "Институт математики имени В.И. Романовского АН Республики Узбекистан", []),
        ("Преподаватель", "2020", "Бухарский государственный университет, Бухара, Узбекистан", []),
    ],
    teach=[
        "<b>Ташкентский международный университет</b> (2024 – н.в.): Calculus I; Calculus II; линейная алгебра; дискретные структуры; дифференциальные уравнения; математика для экономистов",
        "<b>Бухарский государственный университет</b> (2020): математический анализ; линейная алгебра",
    ],
    mob=[
        ("Программа обмена Orhun — академическая мобильность преподавателей", "2–9 нояб. 2025", "Istanbul Ticaret University, Стамбул, Турция",
         ["В качестве приглашённого преподавателя совместно провёл 6-часовой семинар повышения квалификации для профессорско-преподавательского состава."]),
        ("Стипендия имени академика Т.А. Сарымсакова — победитель", "янв. 2024",
         "Фонд поддержки математической науки и образования, Институт математики имени В.И. Романовского", []),
    ],
    in_uz="(на узбекском)", in_ru="(на русском)",
    skills=[("Вычисления", "Maple (символьные и численные расчёты, проверка оптимальных коэффициентов)"),
            ("Научная вёрстка", "LaTeX (научные статьи, учебные материалы)"),
            ("Языки", "узбекский (родной) · английский (средний; академическое чтение и письмо) · турецкий (средний)")],
    refs="Проф. Х.М. Шадиметов — научный руководитель, Институт математики имени В.И. Романовского",
    refs_more="Дополнительные рекомендации — по запросу.",
    footer="© 2026 Жавлон Р. Давронов · Обновлено: декабрь 2026",
)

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
  <img class="avatar" src="Davronov_J_R.webp" alt="{T['name']}">
  <div>
    <h1>{T['name']}</h1>
    <p class="role">{T['role']}</p>
    <div class="links">{links}</div>
    <div class="cvbtn"><a class="btn" href="Javlon_Davronov_CV.pdf" download>⬇ {T['cv_pdf']}</a> <a class="btn ghost" href="3-4-shakl_Davronov_J_R.docx" download>⬇ {T['form34']}</a></div>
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
    cvpdf.build_pdf(EN, OUT)
