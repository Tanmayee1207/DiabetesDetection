"""Red glassmorphism theme: colour palette and global CSS."""

import streamlit as st

BACKGROUND = "#FFF5F5"
SECONDARY_BG = "#FCE4E4"
PRIMARY = "#C62828"
ACCENT = "#E85D5D"
DEEP = "#8E1B1B"
GLASS = "rgba(255, 255, 255, 0.75)"
TEXT = "#292929"
MUTED = "#777777"
SUCCESS = "#2E7D32"  # used only for the "Non-Diabetic" check mark

FONT = "'Plus Jakarta Sans', 'Segoe UI', system-ui, -apple-system, sans-serif"

_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {{
  --bg: {BACKGROUND}; --bg2: {SECONDARY_BG}; --primary: {PRIMARY};
  --accent: {ACCENT}; --deep: {DEEP}; --glass: {GLASS};
  --text: {TEXT}; --muted: {MUTED}; --success: {SUCCESS};
  --radius: 20px;
  --border: 1px solid rgba(255, 255, 255, 0.9);
  --shadow: 0 10px 30px rgba(142, 27, 27, 0.08), 0 2px 6px rgba(142, 27, 27, 0.04);
  --shadow-hover: 0 16px 40px rgba(142, 27, 27, 0.13), 0 3px 8px rgba(142, 27, 27, 0.06);
}}

/* ---------- Base ---------- */
.stApp {{
  background:
    radial-gradient(900px 520px at 100% -5%, rgba(232, 93, 93, 0.20), transparent 60%),
    radial-gradient(700px 480px at -5% 105%, rgba(198, 40, 40, 0.12), transparent 60%),
    linear-gradient(180deg, var(--bg) 0%, var(--bg2) 100%);
  background-attachment: fixed;
  color: var(--text);
}}
.stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button,
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp td, .stApp th,
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] *, .glass, .glass * {{
  font-family: {FONT};
}}
header[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stMainBlockContainer"] {{ padding-top: 2.5rem; padding-bottom: 3rem; max-width: 1180px; }}
[data-testid="stMarkdownContainer"] p {{ line-height: 1.6; }}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {{
  background: rgba(255, 255, 255, 0.62);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border-right: 1px solid rgba(198, 40, 40, 0.10);
}}
section[data-testid="stSidebar"] [data-testid="stPageLink"] a {{
  border-radius: 12px; padding: 0.55rem 0.8rem; margin: 2px 0;
  transition: background 0.2s ease, transform 0.2s ease;
}}
section[data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {{
  background: rgba(232, 93, 93, 0.10); transform: translateX(2px);
}}
section[data-testid="stSidebar"] [data-testid="stPageLink"] a[aria-current="page"],
section[data-testid="stSidebar"] [data-testid="stPageLink"] a[class*="active"] {{
  background: linear-gradient(135deg, rgba(198, 40, 40, 0.14), rgba(232, 93, 93, 0.10));
  box-shadow: inset 3px 0 0 var(--primary);
}}
section[data-testid="stSidebar"] [data-testid="stPageLink"] a p {{ font-weight: 600; color: var(--text); }}
section[data-testid="stSidebar"] [data-testid="stPageLink"] a span[data-testid="stIconMaterial"] {{ color: var(--primary); }}

/* ---------- Glass surfaces ---------- */
.glass, [class*="st-key-glass"] {{
  background: var(--glass);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
  border: var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  transition: box-shadow 0.25s ease, transform 0.25s ease;
}}
.glass {{ padding: 1.4rem 1.5rem; }}
[class*="st-key-glass"] {{ padding: 1.4rem 1.5rem 1.2rem; }}
[data-testid="stForm"] [class*="st-key-glass_group"] {{ margin-bottom: 0.4rem; }}
.glass.lift:hover {{ box-shadow: var(--shadow-hover); transform: translateY(-2px); }}

/* ---------- Buttons ---------- */
.stButton > button, [data-testid="stFormSubmitButton"] > button {{
  border-radius: 12px; font-weight: 600; padding: 0.6rem 1.3rem;
  transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
}}
button[kind="primary"], button[kind="primaryFormSubmit"],
button[data-testid="stBaseButton-primary"], button[data-testid="stBaseButton-primaryFormSubmit"] {{
  background: linear-gradient(135deg, var(--accent) 0%, var(--primary) 55%, var(--deep) 100%);
  border: none; color: #fff;
  box-shadow: 0 8px 20px rgba(198, 40, 40, 0.28);
}}
button[kind="primary"]:hover, button[kind="primaryFormSubmit"]:hover,
button[data-testid="stBaseButton-primary"]:hover, button[data-testid="stBaseButton-primaryFormSubmit"]:hover {{
  transform: translateY(-1px); filter: brightness(1.05);
  box-shadow: 0 12px 26px rgba(198, 40, 40, 0.34); color: #fff; border: none;
}}
button[kind="secondary"], button[data-testid="stBaseButton-secondary"] {{
  background: rgba(255, 255, 255, 0.8); border: 1px solid rgba(198, 40, 40, 0.25); color: var(--deep);
}}
button[kind="secondary"]:hover, button[data-testid="stBaseButton-secondary"]:hover {{
  border-color: var(--primary); color: var(--primary); background: #fff;
}}

/* ---------- Inputs ---------- */
[data-testid="stNumberInput"] input {{ background: rgba(255, 255, 255, 0.9); }}
[data-testid="stNumberInput"] > div > div {{ border-radius: 12px; }}
[data-testid="stWidgetLabel"] p {{ font-weight: 600; font-size: 0.9rem; color: var(--text); }}
[data-testid="stForm"] {{ border: none; padding: 0; background: transparent; }}

/* ---------- Typography helpers ---------- */
.eyebrow {{ text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.72rem; font-weight: 700; color: var(--primary); margin: 0 0 0.35rem; }}
.page-title {{ font-size: 2.1rem; font-weight: 800; color: var(--text); letter-spacing: -0.02em; margin: 0; line-height: 1.2; }}
.page-sub {{ color: var(--muted); font-size: 1rem; margin: 0.45rem 0 0; max-width: 680px; }}
.card-title {{ display: flex; align-items: center; gap: 0.6rem; font-weight: 700; font-size: 1.02rem; color: var(--text); margin: 0 0 0.9rem; }}
.card-title .ico {{ width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center;
  background: linear-gradient(135deg, rgba(232, 93, 93, 0.16), rgba(198, 40, 40, 0.10)); color: var(--primary); flex: none; }}
.muted {{ color: var(--muted); }}

/* ---------- Hero ---------- */
.st-key-glass_hero {{
  padding: 2.2rem 2.3rem 2rem;
  background:
    radial-gradient(420px 260px at 100% 0%, rgba(232, 93, 93, 0.20), transparent 70%),
    var(--glass);
}}
.st-key-glass_hero .page-title {{ font-size: 2.3rem; max-width: 640px; }}

/* ---------- Stat cards ---------- */
.stat {{ display: flex; flex-direction: column; align-items: flex-start; gap: 0.9rem; padding: 1.3rem 1.4rem; }}
.stat .label, .stat .hint {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.stat .ico {{ width: 48px; height: 48px; border-radius: 14px; display: grid; place-items: center; flex: none; color: #fff;
  background: linear-gradient(135deg, var(--accent), var(--primary)); box-shadow: 0 6px 16px rgba(198, 40, 40, 0.25); }}
.stat .ico.deep {{ background: linear-gradient(135deg, var(--primary), var(--deep)); }}
.stat .ico.soft {{ background: #fff; color: var(--primary); border: 1px solid rgba(198, 40, 40, 0.18); box-shadow: none; }}
.stat .label {{ color: var(--muted); font-size: 0.85rem; font-weight: 600; margin: 0; }}
.stat .value {{ font-size: 1.9rem; font-weight: 800; color: var(--text); margin: 0; line-height: 1.15; }}
.stat .hint {{ color: var(--muted); font-size: 0.78rem; margin: 0; }}

/* ---------- Tables ---------- */
.tbl {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
.tbl th {{ text-align: left; color: var(--muted); font-weight: 600; font-size: 0.75rem; text-transform: uppercase;
  letter-spacing: 0.06em; padding: 0 0.6rem 0.6rem; border-bottom: 1px solid rgba(198, 40, 40, 0.12); }}
.tbl td {{ white-space: nowrap; padding: 0.7rem 0.6rem; border-bottom: 1px solid rgba(198, 40, 40, 0.06); color: var(--text); }}
.tbl tr:last-child td {{ border-bottom: none; }}
.pill {{ display: inline-block; padding: 0.22rem 0.7rem; border-radius: 999px; font-size: 0.78rem; font-weight: 700; }}
.pill.pos {{ background: rgba(198, 40, 40, 0.12); color: var(--deep); }}
.pill.neg {{ background: rgba(46, 125, 50, 0.12); color: var(--success); }}

/* ---------- Result card ---------- */
.result {{ padding: 1.8rem 1.9rem; border-radius: var(--radius); }}
.result.pos {{ background: linear-gradient(135deg, var(--accent) 0%, var(--primary) 50%, var(--deep) 100%); color: #fff;
  box-shadow: 0 18px 40px rgba(198, 40, 40, 0.30); border: none; }}
.result.pos * {{ color: #fff; }}
.result .r-head {{ display: flex; align-items: center; gap: 1rem; }}
.result .r-ico {{ width: 58px; height: 58px; border-radius: 16px; display: grid; place-items: center; flex: none; }}
.result.pos .r-ico {{ background: rgba(255, 255, 255, 0.18); }}
.result.neg .r-ico {{ background: rgba(46, 125, 50, 0.12); color: var(--success); }}
.result .r-label {{ font-size: 0.78rem; letter-spacing: 0.12em; text-transform: uppercase; font-weight: 700; margin: 0; opacity: 0.85; }}
.result .r-value {{ font-size: 2rem; font-weight: 800; margin: 0; line-height: 1.15; letter-spacing: -0.01em; }}
.result.neg .r-value {{ color: var(--text); }}
.result .r-text {{ margin: 1rem 0 0; font-size: 0.95rem; line-height: 1.6; }}
.result.neg .r-text {{ color: var(--muted); }}

.notes {{ list-style: none; padding: 0; margin: 0; }}
.notes li {{ display: flex; gap: 0.6rem; align-items: flex-start; padding: 0.45rem 0; color: var(--text); font-size: 0.92rem; }}
.notes .dot {{ width: 8px; height: 8px; border-radius: 50%; background: var(--accent); margin-top: 0.5rem; flex: none; }}
.notes .dot.ok {{ background: var(--success); }}

.disclaimer {{ display: flex; gap: 0.75rem; align-items: flex-start; padding: 1rem 1.2rem; border-radius: 14px;
  background: rgba(252, 228, 228, 0.7); border: 1px solid rgba(198, 40, 40, 0.15); color: var(--deep); font-size: 0.86rem; line-height: 1.55; }}
.disclaimer svg {{ flex: none; margin-top: 2px; }}

/* ---------- Empty state ---------- */
.empty {{ text-align: center; padding: 2.2rem 1.5rem; }}
.empty .ico {{ width: 56px; height: 56px; margin: 0 auto 0.8rem; border-radius: 16px; display: grid; place-items: center;
  background: rgba(232, 93, 93, 0.12); color: var(--primary); }}
.empty h4 {{ margin: 0 0 0.3rem; font-size: 1.05rem; font-weight: 700; color: var(--text); }}
.empty p {{ margin: 0; color: var(--muted); font-size: 0.9rem; }}

/* ---------- Info lists (About page) ---------- */
.info-list {{ margin: 0; padding-left: 1.1rem; }}
.info-list li {{ margin: 0.35rem 0; color: var(--text); font-size: 0.93rem; line-height: 1.55; }}
.info-list li::marker {{ color: var(--accent); }}
.kv {{ display: grid; grid-template-columns: minmax(90px, auto) 1fr; gap: 0.5rem 1rem; font-size: 0.88rem; margin: 0; }}
.kv dt {{ color: var(--muted); font-weight: 600; }}
.kv dd {{ margin: 0; color: var(--text); font-weight: 600; }}

/* ---------- Brand (sidebar) ---------- */
.brand {{ display: flex; align-items: center; gap: 0.7rem; padding: 0.2rem 0.2rem 1.1rem; }}
.brand .logo {{ width: 40px; height: 40px; border-radius: 12px; display: grid; place-items: center; color: #fff; flex: none;
  background: linear-gradient(135deg, var(--accent), var(--primary) 55%, var(--deep)); box-shadow: 0 6px 16px rgba(198, 40, 40, 0.3); }}
.brand .name {{ font-weight: 800; font-size: 1.02rem; color: var(--text); line-height: 1.15; margin: 0; }}
.brand .tag {{ font-size: 0.74rem; color: var(--muted); margin: 0; }}
.side-note {{ font-size: 0.78rem; color: var(--muted); line-height: 1.5; padding: 0.9rem 1rem; border-radius: 14px;
  background: rgba(255, 255, 255, 0.6); border: 1px solid rgba(198, 40, 40, 0.10); }}

/* ---------- Charts ---------- */
[data-testid="stVegaLiteChart"] {{ background: transparent; }}

@media (max-width: 640px) {{
  .page-title {{ font-size: 1.6rem; }}
  .st-key-glass_hero {{ padding: 1.5rem; }}
  .st-key-glass_hero .page-title {{ font-size: 1.7rem; }}
  .result .r-value {{ font-size: 1.6rem; }}
}}
</style>
"""


def apply() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)
