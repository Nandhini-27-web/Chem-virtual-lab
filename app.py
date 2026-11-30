"""Molecule Explorer - Streamlit version."""
import math
from html import escape

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Molecule Explorer | Chemistry Learning Lab",
                   page_icon="🧪", layout="wide")

# ---------------------------------------------------------------- DATA
MOLECULES = [
    {"id": "water", "name": "Water", "formula": "H₂O", "plain": "H2O", "mass": "18.015 g/mol",
     "type": "Inorganic", "common": "Water",
     "uses": "Drinking, cleaning, solvent in laboratories",
     "explain": "Each water molecule has two hydrogen atoms bonded to one oxygen atom.",
     "atoms": [("O", 0, 0), ("H", -72, 48), ("H", 72, 48)], "bonds": [(0, 1), (0, 2)]},
    {"id": "carbon-dioxide", "name": "Carbon dioxide", "formula": "CO₂", "plain": "CO2",
     "mass": "44.01 g/mol", "type": "Inorganic", "common": "CO₂ gas",
     "uses": "Carbonated drinks, photosynthesis, fire extinguishers",
     "explain": "One carbon atom is joined to two oxygen atoms.",
     "atoms": [("C", 0, 0), ("O", -82, 0), ("O", 82, 0)], "bonds": [(0, 1), (0, 2)]},
    {"id": "methane", "name": "Methane", "formula": "CH₄", "plain": "CH4", "mass": "16.04 g/mol",
     "type": "Organic", "common": "Natural gas component",
     "uses": "Fuel and production of chemicals",
     "explain": "Methane is the simplest hydrocarbon. It contains one carbon and four hydrogen atoms.",
     "atoms": [("C", 0, 0), ("H", -70, -45), ("H", 70, -45), ("H", -70, 45), ("H", 70, 45)],
     "bonds": [(0, 1), (0, 2), (0, 3), (0, 4)]},
    {"id": "glucose", "name": "Glucose", "formula": "C₆H₁₂O₆", "plain": "C6H12O6",
     "mass": "180.16 g/mol", "type": "Biomolecule", "common": "Simple sugar",
     "uses": "Main energy source for cells; present in fruits",
     "explain": "Glucose is a sugar that cells can use to release energy.",
     "atoms": [("C", -60, -10), ("C", 0, -45), ("C", 60, -10), ("C", 60, 55), ("C", 0, 85),
               ("C", -60, 55), ("O", -105, 20), ("O", 105, 20)],
     "bonds": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6), (2, 7)]},
    {"id": "sodium-chloride", "name": "Sodium chloride", "formula": "NaCl", "plain": "NaCl",
     "mass": "58.44 g/mol", "type": "Inorganic", "common": "Table salt",
     "uses": "Food seasoning and preparation of saline solutions",
     "explain": "Sodium chloride is an ionic compound made of sodium ions and chloride ions.",
     "atoms": [("Na", 0, 0), ("Cl", 95, 0)], "bonds": [(0, 1)]},
    {"id": "ammonia", "name": "Ammonia", "formula": "NH₃", "plain": "NH3", "mass": "17.031 g/mol",
     "type": "Inorganic", "common": "Ammonia gas",
     "uses": "Fertilizers and some cleaning products",
     "explain": "Ammonia contains one nitrogen atom and three hydrogen atoms.",
     "atoms": [("N", 0, 0), ("H", -70, 45), ("H", 70, 45), ("H", 0, -75)],
     "bonds": [(0, 1), (0, 2), (0, 3)]},
    {"id": "ethanol", "name": "Ethanol", "formula": "C₂H₆O", "plain": "C2H6O",
     "mass": "46.07 g/mol", "type": "Organic", "common": "Ethyl alcohol",
     "uses": "Laboratory solvent, sanitizers and fuel blending",
     "explain": "Ethanol is an organic molecule with two carbon atoms, six hydrogen atoms and one oxygen atom.",
     "atoms": [("C", -45, 0), ("C", 35, 0), ("O", 100, 0), ("H", -90, -45), ("H", -90, 45),
               ("H", 0, -55), ("H", 0, 55), ("H", 100, -45)],
     "bonds": [(0, 1), (1, 2), (0, 3), (0, 4), (1, 5), (1, 6), (2, 7)]},
    {"id": "oxygen", "name": "Oxygen", "formula": "O₂", "plain": "O2", "mass": "32.00 g/mol",
     "type": "Inorganic", "common": "Oxygen gas",
     "uses": "Respiration and medical oxygen supply",
     "explain": "Oxygen gas normally exists as a molecule containing two oxygen atoms.",
     "atoms": [("O", -48, 0), ("O", 48, 0)], "bonds": [(0, 1)]},
]
BY_ID = {m["id"]: m for m in MOLECULES}

QUIZ = [
    {"q": "What is the chemical formula of water?", "opts": ["CO₂", "H₂O", "NaCl"], "a": 1},
    {"q": "What does molar mass usually measure?",
     "opts": ["Mass of one mole", "Number of colors", "Volume of a cell"], "a": 0},
    {"q": "Which molecule is a simple sugar?",
     "opts": ["Glucose", "Oxygen", "Sodium chloride"], "a": 0},
]

PAGES = {"home": "Home", "library": "Molecule Library", "learn": "Learn Chemistry",
         "quiz": "Quick Quiz", "report": "Study Report"}

ATOM_COLORS = {"C": "#505b66", "H": "#f5f7fa", "O": "#e05252", "N": "#477bd1",
               "Na": "#a879d6", "Cl": "#45a86b"}

# ---------------------------------------------------------------- STYLE
st.markdown("""
<style>
.block-container{max-width:1100px;padding-top:1rem}
.hero{background:linear-gradient(120deg,#153b5c,#2377b8);color:white;padding:22px 20px;
      border-radius:16px;display:flex;justify-content:space-between;align-items:center;
      flex-wrap:wrap;gap:12px;margin-bottom:12px}
.hero .brand{font-size:24px;font-weight:800}
.hero .brand small{display:block;font-size:12px;font-weight:500;opacity:.85}
.hero .pill{border:1px solid #ffffff55;border-radius:999px;padding:7px 12px;font-size:12px}
.tag{display:inline-block;font-size:11px;background:#dff4fa;color:#15506b;border-radius:999px;
     padding:4px 8px;font-weight:700}
.formula{font-size:23px;font-weight:800;color:#153b5c;margin:4px 0}
.note{padding:12px;border-radius:11px;background:#f3f8fc;margin-top:10px;color:#243746}
.note h3{margin:0 0 6px 0;font-size:16px}
.note p{margin:4px 0;color:#687b8b}
.result{padding:12px;border-radius:10px;background:#e8f6ee;margin-top:10px;font-weight:700;color:#243746}
.facts{display:grid;grid-template-columns:120px 1fr;gap:8px;margin:12px 0}
.facts .k{color:#687b8b;font-weight:700}
.viewer{background:radial-gradient(circle at center,#fff 0,#f0f7fc 75%);
        border:1px solid #dce5ed;border-radius:14px;padding:6px}
.footer{text-align:center;color:#687b8b;font-size:12px;padding:22px}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- STATE
ss = st.session_state
ss.setdefault("page", "home")
ss.setdefault("current", "water")
ss.setdefault("rotation", 0)
ss.setdefault("lib_search", "")


def go(page):
    ss.page = page


def open_molecule(mol_id):
    if mol_id in BY_ID:
        ss.current = mol_id
        ss.rotation = 0
        ss.page = "detail"


def search_from_home():
    q = ss.get("home_search", "").strip().lower()
    ss.lib_search = q
    match = next((m for m in MOLECULES
                  if q and (q in m["name"].lower() or q in m["plain"].lower())), None)
    if match:
        open_molecule(match["id"])
    else:
        ss.page = "library"


def rotate():
    ss.rotation = (ss.rotation + 30) % 360


def reset():
    ss.rotation = 0

# ---------------------------------------------------------------- HELPERS
def molecule_svg(m, rotation=0):
    ang = math.radians(rotation)
    pts = [(x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang))
           for _, x, y in m["atoms"]]
    mx = max([100] + [abs(p[0]) for p in pts] + [abs(p[1]) for p in pts]) + 45
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-mx} {-mx} {mx*2} {mx*2}" '
           f'width="100%" height="300" role="img" aria-label="Simple molecule structure">']
    for a, b in m["bonds"]:
        p, q = pts[a], pts[b]
        svg.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
                   f'stroke="#73899a" stroke-width="8" stroke-linecap="round"/>')
    for (sym, _, _), p in zip(m["atoms"], pts):
        r = 23 if sym == "H" else 30
        txt = "#34495e" if sym == "H" else "white"
        svg.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" '
                   f'fill="{ATOM_COLORS.get(sym, "#888")}" stroke="#607080" stroke-width="2"/>'
                   f'<text x="{p[0]:.1f}" y="{p[1]+6:.1f}" text-anchor="middle" font-size="19" '
                   f'font-weight="700" fill="{txt}" font-family="sans-serif">{sym}</text>')
    svg.append("</svg>")
    return "".join(svg)


def mol_card(m, key_prefix, col):
    with col:
        with st.container(border=True):
            st.markdown(f'<span class="tag">{m["type"]}</span>'
                        f'<div class="formula">{m["formula"]}</div>'
                        f'<b>{m["name"]}</b><br><small>{m["mass"]}</small>',
                        unsafe_allow_html=True)
            st.button("Open", key=f"{key_prefix}_{m['id']}", on_click=open_molecule,
                      args=(m["id"],), use_container_width=True)


def card_grid(mols, key_prefix, per_row=4):
    for i in range(0, len(mols), per_row):
        cols = st.columns(per_row)
        for m, col in zip(mols[i:i + per_row], cols):
            mol_card(m, key_prefix, col)


def report_html(m):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>{escape(m['name'])} - Study Report</title>
<style>body{{font-family:system-ui,Arial,sans-serif;max-width:700px;margin:30px auto;color:#243746}}
h1{{color:#153b5c}}.f{{font-size:28px;font-weight:800;color:#153b5c}}</style></head><body>
<h1>{escape(m['name'])}</h1><div class="f">{m['formula']}</div>
{molecule_svg(m)}
<p><b>Molar mass:</b> {m['mass']}</p><p><b>Category:</b> {m['type']}</p>
<p><b>Common name:</b> {escape(m['common'])}</p><p><b>Uses:</b> {escape(m['uses'])}</p>
<p>{escape(m['explain'])}</p>
<p><small>Tip: open this file in a browser and use Print → Save as PDF.</small></p>
</body></html>"""

# ---------------------------------------------------------------- HEADER + NAV
st.markdown("""
<div class="hero"><div class="brand">🧪 Molecule Explorer
<small>Interactive Chemistry Learning Lab</small></div>
<div class="pill">STUDY • EXPLORE • PRACTICE</div></div>
""", unsafe_allow_html=True)

nav_cols = st.columns(len(PAGES))
active = "library" if ss.page == "detail" else ss.page
for (key, label), col in zip(PAGES.items(), nav_cols):
    col.button(label, key=f"nav_{key}", on_click=go, args=(key,),
               type="primary" if active == key else "secondary", use_container_width=True)

# ---------------------------------------------------------------- PAGES
page = ss.page

if page == "home":
    st.title("Welcome to your Chemistry Lab")
    st.caption("Explore common molecules, understand their formulas, and learn chemistry step by step.")
    c1, c2 = st.columns([5, 1])
    c1.text_input("Search", key="home_search", placeholder="Search a molecule: water, glucose...",
                  label_visibility="collapsed", on_change=search_from_home)
    c2.button("Explore", type="primary", on_click=search_from_home, use_container_width=True)

    a, b = st.columns(2)
    a.markdown('<div class="note"><h3>🔬 Explore molecules</h3><p>View formulas, molar mass, '
               'structure and everyday uses.</p></div>', unsafe_allow_html=True)
    b.markdown('<div class="note"><h3>📘 Learn simply</h3><p>Read beginner-friendly chemistry '
               'concepts.</p></div>', unsafe_allow_html=True)
    a.markdown('<div class="note"><h3>🧠 Test yourself</h3><p>Try a short quiz and check your '
               'understanding.</p></div>', unsafe_allow_html=True)
    b.markdown('<div class="note"><h3>📝 Make a report</h3><p>Download the molecule information '
               'and save it as a PDF.</p></div>', unsafe_allow_html=True)

    st.subheader("Popular molecules")
    card_grid(MOLECULES[:4], "pop")

elif page == "library":
    st.title("Molecule Library")
    st.caption("Choose a molecule to open its study page.")
    c1, c2 = st.columns([3, 1])
    c1.text_input("Search by name or formula", key="lib_search",
                  placeholder="Search by name or formula")
    ftype = c2.selectbox("Type", ["All types", "Organic", "Inorganic", "Biomolecule"])
    q = ss.lib_search.strip().lower()
    results = [m for m in MOLECULES
               if (q in m["name"].lower() or q in m["plain"].lower())
               and (ftype == "All types" or m["type"] == ftype)]
    if results:
        card_grid(results, "lib")
    else:
        st.info("No matching molecule found. Try another name or formula.")

elif page == "detail":
    m = BY_ID[ss.current]
    top_l, top_r = st.columns([5, 1])
    top_l.markdown(f'<span class="tag">{m["type"].upper()}</span>', unsafe_allow_html=True)
    top_l.title(m["name"])
    top_l.markdown(f'<div class="formula">{m["formula"]}</div>', unsafe_allow_html=True)
    top_r.button("← Library", on_click=go, args=("library",), use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.subheader("Structure preview")
        components.html(f'<div style="background:radial-gradient(circle at center,#fff 0,#f0f7fc 75%);'
                        f'border:1px solid #dce5ed;border-radius:14px;padding:6px">'
                        f'{molecule_svg(m, ss.rotation)}</div>', height=330)
        st.caption("Simple 2D model: atoms and bonds are shown for learning.")
        b1, b2 = st.columns(2)
        b1.button("Rotate model", on_click=rotate, use_container_width=True)
        b2.button("Reset", on_click=reset, use_container_width=True)
    with right:
        st.subheader("Quick facts")
        st.markdown(f"""<div class="facts">
<div class="k">Molar mass</div><div>{m['mass']}</div>
<div class="k">Category</div><div>{m['type']}</div>
<div class="k">Common name</div><div>{escape(m['common'])}</div>
<div class="k">Uses</div><div>{escape(m['uses'])}</div></div>
<div class="note"><b>Remember:</b><p>{escape(m['explain'])}</p></div>""",
                    unsafe_allow_html=True)

elif page == "learn":
    st.title("Learn Chemistry")
    st.caption("Short notes in simple language.")
    notes = [
        ("1. What is a molecule?",
         "A molecule is a group of two or more atoms chemically joined together. "
         "Example: H₂O contains two hydrogen atoms and one oxygen atom."),
        ("2. What is a chemical formula?",
         "A chemical formula tells us which elements are present and how many atoms of each "
         "element are in a molecule. In CO₂, there is 1 carbon atom and 2 oxygen atoms."),
        ("3. What is molar mass?",
         "Molar mass is the mass of one mole of a substance. It is usually written in grams per "
         "mole (g/mol). Add the atomic masses of all atoms in the formula."),
        ("4. Organic and inorganic molecules",
         "Organic chemistry mainly studies carbon compounds, especially those containing "
         "carbon-hydrogen bonds. Inorganic chemistry studies many other compounds, such as salts, "
         "metals and minerals. There are exceptions, such as CO₂ and carbonates."),
    ]
    for title, body in notes:
        st.markdown(f'<div class="note"><h3>{title}</h3><p>{body}</p></div>',
                    unsafe_allow_html=True)

elif page == "quiz":
    st.title("Quick Quiz")
    st.caption("Choose the correct answer. You can try again.")
    with st.form("quiz_form"):
        picks = []
        for i, item in enumerate(QUIZ):
            picks.append(st.radio(f"{i + 1}. {item['q']}", item["opts"], index=None,
                                  key=f"quiz_{i}"))
        submitted = st.form_submit_button("Check answers", type="primary")
    if submitted:
        score = sum(1 for p, item in zip(picks, QUIZ)
                    if p is not None and item["opts"].index(p) == item["a"])
        msg = "— Excellent!" if score == len(QUIZ) else "— Review the notes and try again."
        st.markdown(f'<div class="result">Your score: {score} / {len(QUIZ)} {msg}</div>',
                    unsafe_allow_html=True)

elif page == "report":
    st.title("Study Report")
    st.caption("Select a molecule, then download the report and save it as PDF from your browser's print menu.")
    ids = [m["id"] for m in MOLECULES]
    sel = st.selectbox("Molecule", ids, format_func=lambda i: BY_ID[i]["name"],
                       index=ids.index(ss.current))
    m = BY_ID[sel]
    st.markdown(f"""<div class="note"><h2>{m['name']} ({m['formula']})</h2>
<p><b>Molar mass:</b> {m['mass']}</p><p><b>Category:</b> {m['type']}</p>
<p><b>Uses:</b> {escape(m['uses'])}</p><p>{escape(m['explain'])}</p></div>""",
                unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.download_button("⬇ Download report (HTML → print to PDF)", report_html(m),
                       file_name=f"{m['id']}_report.html", mime="text/html",
                       type="primary", use_container_width=True)
    c2.button("View structure", on_click=open_molecule, args=(m["id"],),
              use_container_width=True)

st.markdown('<div class="footer">Made for personal chemistry practice • '
            'Beginner-friendly study tool</div>', unsafe_allow_html=True)
