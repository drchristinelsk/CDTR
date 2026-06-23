import streamlit as st

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap');

/* ── Root palette ── */
:root {
    --bg:         #0a0010;
    --surface:    #12001f;
    --surface2:   #1a0030;
    --cyan:       #00f5ff;
    --pink:       #ff00a0;
    --purple:     #7f00ff;
    --green:      #00ff9f;
    --text:       #c8c8ff;
    --text-dim:   #6060aa;
    --danger:     #ff3060;
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* Circuit-board background grid */
[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(rgba(0,245,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,245,255,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
}

/* Scanline overlay */
[data-testid="stAppViewContainer"]::after {
    content: "";
    position: fixed;
    inset: 0;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(0,0,0,0.08) 2px,
        rgba(0,0,0,0.08) 4px
    );
    pointer-events: none;
    z-index: 1;
}

[data-testid="stHeader"],
[data-testid="stSidebar"] {
    background-color: var(--surface) !important;
    border-right: 1px solid var(--purple) !important;
}

/* ── Main content ── */
.main .block-container {
    padding-top: 2rem;
    max-width: 820px;
}

/* ── CDTR title ── */
.cdtr-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 2.6rem;
    font-weight: 900;
    text-align: center;
    letter-spacing: 0.15em;
    color: var(--cyan);
    text-shadow:
        0 0 8px var(--cyan),
        0 0 20px var(--cyan),
        0 0 40px var(--purple);
    animation: neon-pulse 2.8s ease-in-out infinite alternate;
    margin-bottom: 0.2rem;
}

.cdtr-subtitle {
    font-family: 'Share Tech Mono', monospace;
    text-align: center;
    font-size: 0.78rem;
    color: var(--pink);
    letter-spacing: 0.25em;
    text-shadow: 0 0 8px var(--pink);
    margin-bottom: 2rem;
}

@keyframes neon-pulse {
    from { text-shadow: 0 0 8px var(--cyan), 0 0 20px var(--cyan), 0 0 40px var(--purple); }
    to   { text-shadow: 0 0 12px var(--cyan), 0 0 35px var(--cyan), 0 0 70px var(--purple), 0 0 100px var(--pink); }
}

/* ── User pill ── */
.user-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    background: var(--surface2);
    border: 1px solid var(--purple);
    border-radius: 2rem;
    padding: 0.35rem 0.9rem;
    font-size: 0.82rem;
    color: var(--cyan);
    box-shadow: 0 0 10px rgba(127,0,255,0.35);
}

.user-pill img {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    border: 1px solid var(--cyan);
}

/* ── Neon card ── */
.neon-card {
    background: var(--surface);
    border: 1px solid var(--purple);
    border-radius: 8px;
    padding: 1.4rem 1.6rem;
    box-shadow:
        0 0 12px rgba(127,0,255,0.3),
        inset 0 0 30px rgba(0,0,0,0.4);
    margin-bottom: 1.2rem;
}

.neon-card-cyan {
    border-color: var(--cyan);
    box-shadow:
        0 0 14px rgba(0,245,255,0.35),
        inset 0 0 30px rgba(0,0,0,0.4);
}

.neon-card-green {
    border-color: var(--green);
    box-shadow:
        0 0 14px rgba(0,255,159,0.4),
        inset 0 0 30px rgba(0,0,0,0.4);
}

/* ── Section labels ── */
.section-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 0.2em;
    color: var(--pink);
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

/* ── Streamlit widgets ── */
.stTextArea textarea,
.stTextInput input {
    background: var(--surface2) !important;
    border: 1px solid var(--purple) !important;
    color: var(--text) !important;
    font-family: 'Share Tech Mono', monospace !important;
    border-radius: 4px !important;
    transition: border-color 0.2s, box-shadow 0.2s;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 0 2px rgba(0,245,255,0.2) !important;
    outline: none !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: var(--surface2) !important;
    border: 1px dashed var(--purple) !important;
    border-radius: 6px !important;
    transition: border-color 0.2s, box-shadow 0.2s;
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 12px rgba(0,245,255,0.2) !important;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.12em !important;
    background: transparent !important;
    border: 1px solid var(--cyan) !important;
    color: var(--cyan) !important;
    border-radius: 4px !important;
    padding: 0.55rem 1.4rem !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 0 10px rgba(0,245,255,0.25) !important;
    white-space: nowrap !important;
}

.stButton > button:hover {
    background: rgba(0,245,255,0.1) !important;
    box-shadow: 0 0 20px rgba(0,245,255,0.5), 0 0 40px rgba(0,245,255,0.2) !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* Submit button — pink accent */
.submit-btn > button {
    border-color: var(--pink) !important;
    color: var(--pink) !important;
    box-shadow: 0 0 10px rgba(255,0,160,0.3) !important;
    animation: btn-pulse 2s ease-in-out infinite alternate;
}

.submit-btn > button:hover {
    background: rgba(255,0,160,0.12) !important;
    box-shadow: 0 0 22px rgba(255,0,160,0.55), 0 0 45px rgba(255,0,160,0.2) !important;
}

@keyframes btn-pulse {
    from { box-shadow: 0 0 8px rgba(255,0,160,0.3); }
    to   { box-shadow: 0 0 18px rgba(255,0,160,0.6), 0 0 35px rgba(255,0,160,0.2); }
}

/* Logout button — targets the last stColumn in the header row */
[data-testid="stColumn"]:last-child .stButton > button {
    font-size: 0.72rem !important;
    padding: 0.3rem 0.7rem !important;
    border-color: var(--text-dim) !important;
    color: var(--text-dim) !important;
    box-shadow: none !important;
    letter-spacing: 0.06em !important;
}

[data-testid="stColumn"]:last-child .stButton > button:hover {
    border-color: var(--danger) !important;
    color: var(--danger) !important;
    box-shadow: 0 0 10px rgba(255,48,96,0.3) !important;
    background: rgba(255,48,96,0.06) !important;
}

/* ── Success banner ── */
.success-banner {
    background: var(--surface);
    border: 1px solid var(--green);
    border-radius: 8px;
    padding: 1.2rem 1.6rem;
    box-shadow: 0 0 18px rgba(0,255,159,0.35);
}

.success-banner h3 {
    font-family: 'Orbitron', sans-serif;
    color: var(--green);
    text-shadow: 0 0 10px var(--green);
    margin: 0 0 0.5rem 0;
    font-size: 1rem;
    letter-spacing: 0.1em;
}

.success-banner code {
    color: var(--cyan);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.82rem;
}

/* ── Section separator ── */
.section-divider {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent 5%, var(--purple) 35%, var(--cyan) 50%, var(--purple) 65%, transparent 95%);
    margin: 1.6rem 0;
    box-shadow: 0 0 8px rgba(0,245,255,0.2);
}

/* ── Login page ── */
.login-tagline {
    color: var(--text-dim);
    font-size: 0.8rem;
    letter-spacing: 0.15em;
    text-align: center;
    margin-bottom: 1.8rem;
}

/* ── Divider ── */
.neon-divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--purple), var(--cyan), var(--purple), transparent);
    margin: 1.2rem 0;
    opacity: 0.6;
}

/* ── Misc ── */
.stSpinner > div {
    border-top-color: var(--cyan) !important;
}

[data-testid="stAlert"] {
    background: var(--surface2) !important;
    border-color: var(--purple) !important;
}

p, label, .stMarkdown {
    color: var(--text) !important;
}

/* scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--purple); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--cyan); }
</style>
"""


def inject_cyberpunk_css():
    st.markdown(_CSS, unsafe_allow_html=True)
