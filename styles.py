"""Global CSS for FutureAble AI — modern SaaS dashboard look."""
import streamlit as st

CSS = """
<style>
:root{
  --bg:#F8FAFC; --surface:#FFFFFF;
  --text:#0F172A; --muted:#475569;
  --primary:#2563EB; --purple:#8B5CF6;
  --success:#10B981; --warn:#F59E0B;
  --radius:20px;
  --shadow: 0 10px 30px -10px rgba(15,23,42,.12), 0 2px 6px rgba(15,23,42,.04);
}
html, body, [class*="css"], .stApp { background: var(--bg) !important; color: var(--text); font-family: 'Inter','Segoe UI',system-ui,sans-serif; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg,#ffffff 0%, #F1F5F9 100%); border-right: 1px solid #E2E8F0; }
section[data-testid="stSidebar"] * { color: var(--text) !important; }
h1,h2,h3,h4 { color: var(--text); letter-spacing:-.02em; }
.fa-hero{
  background: linear-gradient(135deg, rgba(37,99,235,.10), rgba(139,92,246,.10));
  border:1px solid rgba(255,255,255,.6);
  backdrop-filter: blur(14px);
  border-radius: 28px; padding: 48px; box-shadow: var(--shadow);
}
.fa-card{
  background: var(--surface); border-radius: var(--radius);
  padding: 22px; box-shadow: var(--shadow);
  border:1px solid #EEF2F7; transition: transform .25s ease, box-shadow .25s ease;
}
.fa-card:hover{ transform: translateY(-4px); box-shadow: 0 20px 40px -15px rgba(15,23,42,.18); }
.fa-kpi{ display:flex; flex-direction:column; gap:6px; }
.fa-kpi .label{ color:var(--muted); font-size:.85rem; font-weight:500; }
.fa-kpi .value{ font-size:1.9rem; font-weight:700; color:var(--text); }
.fa-pill{ display:inline-block; padding:4px 12px; border-radius:999px; font-size:.78rem; font-weight:600; }
.fa-pill.blue{ background:rgba(37,99,235,.1); color:var(--primary); }
.fa-pill.purple{ background:rgba(139,92,246,.1); color:var(--purple); }
.fa-pill.green{ background:rgba(16,185,129,.12); color:var(--success); }
.fa-pill.orange{ background:rgba(245,158,11,.12); color:var(--warn); }
.stButton>button{
  background: var(--primary); color:#fff; border:none; border-radius:12px;
  padding:.6rem 1.1rem; font-weight:600; box-shadow: 0 6px 16px -6px rgba(37,99,235,.5);
  transition: transform .15s ease, box-shadow .15s ease;
}
.stButton>button:hover{ transform: translateY(-2px); box-shadow: 0 12px 24px -10px rgba(37,99,235,.6); background:#1d4ed8; }
.stTextInput>div>div>input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"]>div{
  border-radius:12px !important; border:1px solid #E2E8F0 !important; background:#fff !important;
}
.fa-muted{ color: var(--muted); }
.fa-grad-text{ background: linear-gradient(90deg,var(--primary),var(--purple)); -webkit-background-clip:text; background-clip:text; color:transparent; font-weight:800; }
hr{ border:none; border-top:1px solid #E2E8F0; }
.stTabs [data-baseweb="tab-list"]{ gap:8px; }
.stTabs [data-baseweb="tab"]{ background:#fff; border-radius:12px; padding:10px 16px; border:1px solid #E2E8F0; }
.stTabs [aria-selected="true"]{ background: var(--primary) !important; color:#fff !important; }
.fa-timeline-item{ border-left:3px solid var(--primary); padding:12px 18px; margin:10px 0; background:#fff; border-radius:0 14px 14px 0; box-shadow: var(--shadow); }
[data-testid="stSidebar"] label {
    font-size: 17px !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] .stRadio label {
    border-radius: 12px;
    padding: 10px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background: #EEF2FF;
}

footer, #MainMenu { visibility:hidden; }
Also important

In app.py, if you changed to:

choice = option_menu(...)

remove it and go back to:

choice = st.sidebar.radio(
    "Navigate",
    options,
    label_visibility="collapsed"
)

because your second screenshot already looks much better.

If you're not sure whether you changed sidebar_nav(), paste the current sidebar_nav() function and I'll tell you exactly what to keep.
footer, #MainMenu { visibility:hidden; }
</style>
"""

def inject():
    st.markdown(CSS, unsafe_allow_html=True)
