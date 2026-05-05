CSS_STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;0,800;1,400;1,700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap');

/* ══════════════════════════════════════════════════════════
   TOKENS — DARK (défaut : reliure en cuir sombre)
══════════════════════════════════════════════════════════ */
:root {
    --bg-base:        #130f08;
    --bg-card:        #1c1710;
    --bg-elevated:    #26200f;
    --border:         rgba(200, 155, 60, 0.14);
    --border-strong:  rgba(200, 155, 60, 0.26);
    --text-primary:   #f2e8d5;
    --text-muted:     #9c8b6e;
    --text-dim:       #5c4e36;
    --sidebar-bg:     #0e0b06;
    --kpi-shadow:     0 2px 12px rgba(0,0,0,0.50);

    /* Palette librairie (commune aux deux modes) */
    --bordeaux: #9b2335;
    --or:       #c89b3c;
    --foret:    #3d7a5c;
    --rouge:    #c0392b;
    --violet:   #7d5a8a;
    --encre:    #4a6fa5;
    --rose:     #c04a7a;
}

/* ══════════════════════════════════════════════════════════
   TOKENS — LIGHT (parchemin / librairie de jour)
   Détection : attribut injecté par JS OU prefers-color-scheme
══════════════════════════════════════════════════════════ */
[data-bookone-theme="light"],
@media (prefers-color-scheme: light) {
    :root {
        --bg-base:       #fdf6e3;
        --bg-card:       #fef9f0;
        --bg-elevated:   #faf0dc;
        --border:        rgba(155, 35, 53, 0.16);
        --border-strong: rgba(155, 35, 53, 0.30);
        --text-primary:  #1e1008;
        --text-muted:    #7d6248;
        --text-dim:      #b8a48a;
        --sidebar-bg:    #f5ead5;
        --kpi-shadow:    0 2px 10px rgba(155,35,53,0.10);
    }
}

/* ── Base ────────────────────────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'Lora', Georgia, serif;
}

.stApp {
    background: var(--bg-base) !important;
    color: var(--text-primary);
}

/* ── Sidebar ─────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: var(--sidebar-bg) !important;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: var(--text-muted) !important; }
section[data-testid="stSidebar"] b { color: var(--text-primary) !important; }

/* ── Logo sidebar – ex-libris ────────────────────────────── */
.sidebar-logo {
    text-align: center;
    padding: 1.6rem 0.8rem 1.4rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1.2rem;
}
.sidebar-logo::before,
.sidebar-logo::after {
    content: '✦ ─────────────── ✦';
    display: block;
    font-size: 0.45rem;
    color: var(--or);
    letter-spacing: 0.05em;
    opacity: 0.7;
}
.sidebar-logo::before { margin-bottom: 0.5rem; }
.sidebar-logo::after  { margin-top: 0.5rem; }
.sidebar-logo-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.45rem;
    font-weight: 800;
    font-style: italic;
    color: var(--or) !important;
    letter-spacing: 0.01em;
    line-height: 1.1;
}
.sidebar-logo-sub {
    font-family: 'Lora', serif;
    font-size: 0.6rem;
    color: var(--text-dim) !important;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    margin-top: 3px;
}

/* ── Header ──────────────────────────────────────────────── */
.dash-header {
    font-family: 'Playfair Display', serif;
    font-weight: 800;
    font-size: 2.1rem;
    letter-spacing: -0.01em;
    color: var(--text-primary);
    margin-bottom: 0;
    line-height: 1;
}
.dash-header span { color: var(--or); font-style: italic; }
.dash-sub {
    font-family: 'Lora', serif;
    font-size: 0.72rem;
    color: var(--text-muted);
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-top: 5px;
    margin-bottom: 1.5rem;
}

/* ── KPI Cards ───────────────────────────────────────────── */
.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 1.25rem 1.4rem 1.1rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s, box-shadow 0.2s;
    box-shadow: var(--kpi-shadow);
    height: 100%;
    box-sizing: border-box;
}
.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--accent, #c89b3c) 0%, transparent 75%);
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: -40px; left: -20px;
    width: 110px; height: 110px;
    background: radial-gradient(circle, var(--accent, #c89b3c) 0%, transparent 70%);
    opacity: 0.05;
    pointer-events: none;
}
.kpi-label {
    font-family: 'Lora', serif;
    font-size: 0.64rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.6rem;
    font-weight: 600;
}
.kpi-value {
    font-family: 'Playfair Display', serif;
    font-size: 1.85rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1;
}
.kpi-sub {
    font-family: 'Lora', serif;
    font-size: 0.7rem;
    color: var(--text-muted);
    margin-top: 3px;
    font-style: italic;
}
.kpi-bar-track {
    background: rgba(200,155,60,0.10);
    border-radius: 2px;
    height: 3px;
    margin: 0.65rem 0 0.5rem;
    overflow: hidden;
}
.kpi-bar-fill {
    height: 100%;
    border-radius: 2px;
    background: var(--accent, #c89b3c);
    transition: width 0.6s ease;
}
.kpi-delta {
    font-family: 'Lora', serif;
    font-size: 0.72rem;
    margin-top: 0.3rem;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 4px;
}
.delta-pos { color: var(--foret); }
.delta-neg { color: var(--rouge); }
.delta-neu { color: var(--or); }

/* ── Section title ───────────────────────────────────────── */
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 0.92rem;
    font-weight: 700;
    font-style: italic;
    color: var(--text-primary);
    letter-spacing: 0.01em;
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1rem;
    padding-bottom: 0.55rem;
    border-bottom: 1px solid var(--border);
}
.section-title::before {
    content: '';
    display: inline-block;
    width: 3px;
    height: 14px;
    background: var(--accent, #c89b3c);
    border-radius: 1px;
    flex-shrink: 0;
}

/* ── Phase badges ────────────────────────────────────────── */
.phase-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 12px;
    border-radius: 2px;
    font-family: 'Lora', serif;
    font-size: 0.66rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
.p1 { background: rgba(200,155,60,0.12); color: #c89b3c; border: 1px solid rgba(200,155,60,0.30); }
.p2 { background: rgba(155,35,53,0.12);  color: #c05060; border: 1px solid rgba(155,35,53,0.30); }
.p3 { background: rgba(61,122,92,0.12);  color: #3d7a5c; border: 1px solid rgba(61,122,92,0.30); }
.pg { background: rgba(74,111,165,0.12); color: #4a6fa5; border: 1px solid rgba(74,111,165,0.30); }

/* ── Risk pills ──────────────────────────────────────────── */
.risk-high { background: rgba(192,57,43,0.14);  color: #e06050; border: 1px solid rgba(192,57,43,0.30);  padding: 3px 10px; border-radius: 2px; font-family:'Lora',serif; font-size:0.66rem; font-weight:700; letter-spacing:0.08em; }
.risk-med  { background: rgba(200,155,60,0.14); color: #c89b3c; border: 1px solid rgba(200,155,60,0.30); padding: 3px 10px; border-radius: 2px; font-family:'Lora',serif; font-size:0.66rem; font-weight:700; letter-spacing:0.08em; }
.risk-low  { background: rgba(61,122,92,0.14);  color: #3d7a5c; border: 1px solid rgba(61,122,92,0.30);  padding: 3px 10px; border-radius: 2px; font-family:'Lora',serif; font-size:0.66rem; font-weight:700; letter-spacing:0.08em; }

/* ── Stat row ────────────────────────────────────────────── */
.stat-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.52rem 0;
    border-bottom: 1px solid var(--border);
    font-family: 'Lora', serif;
    font-size: 0.8rem;
}
.stat-row:last-child { border-bottom: none; }
.stat-row-label { color: var(--text-muted); font-style: italic; }
.stat-row-value { color: var(--text-primary); font-weight: 600; font-family: 'Playfair Display', serif; }

/* ── Phase health row ────────────────────────────────────── */
.phase-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 1rem;
    font-family: 'Lora', serif;
    font-size: 0.8rem;
}
.phase-row-name { color: var(--text-muted); width: 180px; flex-shrink: 0; font-style: italic; }
.phase-row-bar  { flex: 1; background: rgba(200,155,60,0.08); border-radius: 2px; height: 6px; overflow: hidden; }
.phase-row-fill { height: 100%; border-radius: 2px; }
.phase-row-pct  { color: var(--text-primary); font-weight: 700; width: 38px; text-align: right; font-family: 'Playfair Display', serif; font-size: 0.88rem; }

/* ── Streamlit overrides ─────────────────────────────────── */
hr { border-color: var(--border) !important; }
.stSelectbox label, .stRadio label {
    color: var(--text-muted) !important;
    font-family: 'Lora', serif !important;
    font-size: 0.7rem !important;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
div[data-testid="stMetricValue"] { font-family: 'Playfair Display', serif; color: var(--text-primary); }
.stButton button {
    background: var(--bordeaux) !important;
    color: #f2e8d5 !important;
    border: 1px solid rgba(200,155,60,0.3) !important;
    font-family: 'Lora', serif !important;
    font-weight: 600 !important;
    border-radius: 3px !important;
    padding: 0.5rem 1.3rem !important;
}
.js-plotly-plot .plotly { border-radius: 4px; }

/* ── Info box ────────────────────────────────────────────── */
.info-box {
    background: rgba(74,111,165,0.10);
    border: 1px solid rgba(74,111,165,0.22);
    border-radius: 3px;
    padding: 0.75rem 1rem;
    font-family: 'Lora', serif;
    font-size: 0.78rem;
    font-style: italic;
    color: #4a6fa5;
    margin-bottom: 1rem;
}

/* ── Light mode : overrides spécifiques ─────────────────── */
[data-bookone-theme="light"] .info-box {
    background: rgba(74,111,165,0.07);
    color: #34527a;
}
[data-bookone-theme="light"] .kpi-card::before {
    opacity: 0.04;
}
/* Correction texte Streamlit natif en light mode */
[data-bookone-theme="light"] p,
[data-bookone-theme="light"] span:not([class]),
[data-bookone-theme="light"] div[class*="stMarkdown"] {
    color: var(--text-primary);
}
@media (prefers-color-scheme: light) {
    .info-box { background: rgba(74,111,165,0.07); color: #34527a; }
    .kpi-card::before { opacity: 0.04; }
}
</style>
"""
