from __future__ import annotations

from collections import Counter
from datetime import date

import plotly.graph_objects as go
import streamlit as st

from data.phases import PHASES
from data.tasks import TASK_CATEGORIES, TASKS, RESOURCES
from utils.formatting import fmt_eur, progress_bar
from utils.gantt import compute_critical_path, compute_schedule

# ── Constantes ────────────────────────────────────────────────────────────────

_START      = date(2025, 1, 6)
_DURATIONS  = {t["id"]: t["duration"] for t in TASKS}
_LAGS       = {t["id"]: 0             for t in TASKS}
_SCHEDULE   = compute_schedule(TASKS, _START, _DURATIONS, _LAGS)
_CRITICAL   = compute_critical_path(TASKS, _SCHEDULE)
_LAST_TID   = max(_SCHEDULE, key=lambda k: _SCHEDULE[k]["ef_day"])
_END_DATE   = _SCHEDULE[_LAST_TID]["ef"]
_PROJ_DAYS  = _SCHEDULE[_LAST_TID]["ef_day"]
_TOTAL_JH   = sum(t["duration"] for t in TASKS)
_TJMS       = {r: RESOURCES[r]["tjm"] for r in RESOURCES}
_TOTAL_COST = sum(t["duration"] * _TJMS[t["resource"]] for t in TASKS)
_FL_COST    = sum(t["duration"] * _TJMS[t["resource"]] for t in TASKS
                  if RESOURCES[t["resource"]]["type"] == "Freelance")

TOTAL_SLIDES = 10

# ── CSS injecté une seule fois ────────────────────────────────────────────────

_SLIDE_CSS = """
<style>
/* ── Stage ────────────────────────────────────────────────── */
.slide-stage {
    min-height: 460px;
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 2.8rem 3.5rem;
    background: var(--bg-card);
    position: relative;
    box-shadow: var(--kpi-shadow);
    display: flex;
    flex-direction: column;
    justify-content: center;
    overflow: hidden;
}
.slide-stage-cover {
    min-height: 560px;
    background: linear-gradient(135deg, var(--bg-card) 60%, rgba(155,35,53,0.06) 100%);
    border-top: 3px solid var(--or);
}
/* filigrane décoratif */
.slide-stage::after {
    content: '📚';
    position: absolute;
    bottom: -10px; right: 20px;
    font-size: 7rem;
    opacity: 0.04;
    pointer-events: none;
}

/* ── Typographie ──────────────────────────────────────────── */
.slide-chapter {
    font-family: 'Lora', serif;
    font-size: 0.68rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: var(--or);
    margin-bottom: 0.7rem;
}
.slide-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.08;
    margin-bottom: 0.3rem;
}
.slide-title-xl {
    font-size: 3.6rem;
}
.slide-subtitle {
    font-family: 'Lora', serif;
    font-size: 1rem;
    color: var(--text-muted);
    font-style: italic;
    margin-bottom: 1.2rem;
}
.slide-divider {
    width: 52px;
    height: 2px;
    background: var(--or);
    margin: 1rem 0 1.4rem;
    border-radius: 1px;
}
.slide-narrative {
    font-family: 'Lora', serif;
    font-size: 0.97rem;
    color: var(--text-primary);
    line-height: 1.9;
    max-width: 680px;
}
.slide-hl   { color: var(--or);      font-weight: 600; }
.slide-red  { color: var(--rouge);   font-weight: 600; }
.slide-green{ color: var(--foret);   font-weight: 600; }

/* ── KPI strip dans slide ─────────────────────────────────── */
.slide-kpi-row {
    display: flex;
    gap: 2.5rem;
    flex-wrap: wrap;
    margin-top: 1.4rem;
}
.slide-kpi {
    display: flex;
    flex-direction: column;
    gap: 3px;
}
.slide-kpi-val {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1;
}
.slide-kpi-lbl {
    font-family: 'Lora', serif;
    font-size: 0.68rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.12em;
}

/* ── Accent box ───────────────────────────────────────────── */
.slide-accent {
    border-left: 3px solid var(--bordeaux);
    padding: 0.75rem 1.1rem;
    background: rgba(155,35,53,0.06);
    border-radius: 0 3px 3px 0;
    font-family: 'Lora', serif;
    font-size: 0.88rem;
    color: var(--text-primary);
    font-style: italic;
    margin-top: 1.2rem;
}
.slide-accent-or {
    border-left-color: var(--or);
    background: rgba(200,155,60,0.06);
}
.slide-accent-vert {
    border-left-color: var(--foret);
    background: rgba(61,122,92,0.06);
}

/* ── Risk line ─────────────────────────────────────────────── */
.slide-risk-line {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0.45rem 0;
    border-bottom: 1px solid var(--border);
    font-family: 'Lora', serif;
    font-size: 0.8rem;
}
.slide-risk-badge {
    font-size: 0.58rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    white-space: nowrap;
    border-width: 1px;
    border-style: solid;
    padding: 2px 7px;
    border-radius: 2px;
    min-width: 58px;
    text-align: center;
}

/* ── Feature cards ─────────────────────────────────────────── */
.slide-feat-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.8rem;
    margin-top: 1.4rem;
}
.slide-feat-card {
    border: 1px solid var(--border);
    border-radius: 3px;
    padding: 0.9rem;
    background: rgba(200,155,60,0.04);
    text-align: center;
}
.slide-feat-icon { font-size: 1.5rem; margin-bottom: 0.4rem; }
.slide-feat-label {
    font-family: 'Lora', serif;
    font-size: 0.72rem;
    color: var(--text-muted);
    font-style: italic;
}

/* ── Numéro de slide ────────────────────────────────────────── */
.slide-num {
    position: absolute;
    bottom: 1.2rem;
    right: 1.5rem;
    font-family: 'Lora', serif;
    font-size: 0.65rem;
    color: var(--text-dim);
    letter-spacing: 0.12em;
}

/* ── Navigation ─────────────────────────────────────────────── */
.slide-progress-wrap {
    margin-bottom: 1rem;
}
.slide-progress-track {
    background: rgba(200,155,60,0.10);
    border-radius: 2px;
    height: 3px;
    overflow: hidden;
}
.slide-progress-fill {
    height: 100%;
    background: var(--or);
    border-radius: 2px;
    transition: width 0.35s ease;
}
.slide-dots {
    display: flex;
    justify-content: center;
    gap: 6px;
    margin-top: 0.6rem;
}
.slide-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--border);
    display: inline-block;
    transition: background 0.2s;
}
.slide-dot-active {
    background: var(--or);
    width: 18px;
    border-radius: 3px;
}
</style>
"""

# ── Helpers ────────────────────────────────────────────────────────────────────

def _kpi(value: str, label: str, color: str = "var(--text-primary)") -> str:
    return (
        f'<div class="slide-kpi">'
        f'<div class="slide-kpi-val" style="color:{color};">{value}</div>'
        f'<div class="slide-kpi-lbl">{label}</div>'
        f'</div>'
    )


def _risk_badge(level: str) -> tuple[str, str]:
    return {
        "high": ("#c0392b", "CRITIQUE"),
        "med":  ("#c89b3c", "MODÉRÉ"),
        "low":  ("#3d7a5c", "FAIBLE"),
    }[level]


def _risk_line(name: str, level: str) -> str:
    col, lbl = _risk_badge(level)
    return (
        f'<div class="slide-risk-line">'
        f'<span class="slide-risk-badge" style="color:{col};border-color:{col};">{lbl}</span>'
        f'<span style="color:var(--text-primary);">{name}</span>'
        f'</div>'
    )


def _slide_num(current: int) -> str:
    return f'<div class="slide-num">{current} / {TOTAL_SLIDES}</div>'


def _plotly_base(height: int = 240) -> dict:
    return dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Lora, Georgia, serif", color="#9c8b6e", size=11),
        height=height,
        margin=dict(l=10, r=10, t=20, b=30),
        xaxis=dict(gridcolor="#26200f", linecolor="#26200f"),
        yaxis=dict(gridcolor="#26200f", linecolor="#26200f"),
    )


# ── SLIDES ─────────────────────────────────────────────────────────────────────

def _slide_cover():
    st.markdown(f"""
    <div class="slide-stage slide-stage-cover">
        <div class="slide-chapter">Startup BookOne · MVP 2025</div>
        <div class="slide-title slide-title-xl">
            Tous les livres<br>à <span class="slide-hl">1 €</span>
        </div>
        <div class="slide-divider"></div>
        <div class="slide-subtitle">
            Le parcours budgétaire de notre MVP — de l'idée à la livraison
        </div>
        <div class="slide-kpi-row">
            {_kpi("86 000 €", "Budget total", "var(--or)")}
            {_kpi("30", "Tâches planifiées")}
            {_kpi("50 j", "Durée projet")}
            {_kpi("4", "Membres d'équipe")}
        </div>
        <div class="slide-narrative" style="margin-top:1.8rem;">
            Du <span class="slide-hl">6 janvier 2025</span> au
            <span class="slide-hl">{_END_DATE.strftime("%-d %B %Y")}</span>,
            une équipe de 4 personnes a conçu, développé et livré une application mobile
            permettant d'acheter n'importe quel livre à 1€.
        </div>
        {_slide_num(1)}
    </div>
    """, unsafe_allow_html=True)


def _slide_concept():
    features = [
        ("📖", "Catalogue géolocalisé"),
        ("📷", "Scan ISBN × 3"),
        ("💶", "Achat à 1 €"),
        ("🤝", "Remise en main propre"),
        ("💬", "Messagerie P2P"),
        ("🔔", "Notifications push"),
        ("👤", "Mode invité"),
        ("🌠", "Wishlist livres"),
    ]
    feats_html = "".join(
        f'<div class="slide-feat-card">'
        f'<div class="slide-feat-icon">{ico}</div>'
        f'<div class="slide-feat-label">{lbl}</div>'
        f'</div>'
        for ico, lbl in features
    )
    st.markdown(f"""
    <div class="slide-stage">
        <div class="slide-chapter">Chapitre I · L'idée</div>
        <div class="slide-title">Comment<br>ça marche ?</div>
        <div class="slide-divider"></div>
        <div class="slide-narrative">
            L'utilisateur <span class="slide-hl">scanne 3 livres</span> dont il souhaite se débarrasser
            pour débloquer le droit d'acheter un livre à <span class="slide-hl">1 €</span>.
            La livraison se fait en main propre — l'euro n'est encaissé qu'à la remise confirmée.
        </div>
        <div class="slide-feat-grid">
            {feats_html}
        </div>
        <div class="slide-accent">
            Un modèle d'économie circulaire du livre : <strong>zéro stock, zéro logistique centralisée</strong>,
            une communauté auto-organisée autour du partage.
        </div>
        {_slide_num(2)}
    </div>
    """, unsafe_allow_html=True)


def _slide_equipe():
    pct_fl = round(_FL_COST / _TOTAL_COST * 100)
    _COLORS = {"CDI": "var(--encre)", "Freelance": "var(--bordeaux)",
               "Alternant": "var(--foret)", "Stagiaire": "var(--or)"}
    members_html = ""
    for name, info in RESOURCES.items():
        days = sum(t["duration"] for t in TASKS if t["resource"] == name)
        cost = days * info["tjm"]
        col  = _COLORS[info["type"]]
        members_html += (
            f'<div style="flex:1;min-width:155px;background:rgba(0,0,0,0.15);'
            f'border:1px solid var(--border);border-left:3px solid {col};'
            f'border-radius:3px;padding:1rem;">'
            f'<div style="font-family:\'Lora\',serif;font-size:0.58rem;letter-spacing:0.15em;'
            f'text-transform:uppercase;color:{col};margin-bottom:0.3rem;">'
            f'{info["type"]} · {info["tjm"]} €/j</div>'
            f'<div style="font-family:\'Playfair Display\',serif;font-size:0.95rem;'
            f'font-weight:700;color:var(--text-primary);">{name}</div>'
            f'<div style="font-family:\'Lora\',serif;font-size:0.75rem;color:var(--text-muted);'
            f'margin-top:3px;">{days} j · {fmt_eur(cost)}</div>'
            f'</div>'
        )

    st.markdown(f"""
    <div class="slide-stage">
        <div class="slide-chapter">Chapitre II · L'équipe</div>
        <div class="slide-title">4 talents,<br>une mission</div>
        <div class="slide-divider"></div>
        <div style="display:flex;gap:0.8rem;flex-wrap:wrap;margin-bottom:1.4rem;">
            {members_html}
        </div>
        <div class="slide-kpi-row">
            {_kpi(fmt_eur(_TOTAL_COST), "Budget RH estimé")}
            {_kpi(f"{_TOTAL_JH} j", "Jours / homme")}
            {_kpi(f"{pct_fl} %", "Part freelance", "var(--bordeaux)")}
        </div>
        <div class="slide-accent">
            Le freelance backend représente <strong>{pct_fl} %</strong> du coût RH total.
            Un levier de flexibilité technique, mais une <strong>dépendance à piloter</strong>
            tout au long du projet.
        </div>
        {_slide_num(3)}
    </div>
    """, unsafe_allow_html=True)


def _slide_planning():
    cat_counts = Counter(t["category"] for t in TASKS)
    cats   = list(TASK_CATEGORIES.keys())
    counts = [cat_counts.get(c, 0) for c in cats]
    colors = [TASK_CATEGORIES[c] for c in cats]
    days_by_cat = {c: sum(t["duration"] for t in TASKS if t["category"] == c) for c in cats}

    fig = go.Figure(go.Bar(
        x=cats, y=counts,
        marker_color=colors, marker_line_width=0,
        text=[f"{n}<br><span style='font-size:9px'>{days_by_cat[c]}j</span>" for c, n in zip(cats, counts)],
        textposition="outside",
        textfont=dict(size=10, family="Lora, Georgia, serif"),
        hovertemplate="<b>%{x}</b><br>%{y} tâches · %{customdata} j<extra></extra>",
        customdata=[days_by_cat[c] for c in cats],
    ))
    fig.update_layout(
        **_plotly_base(200),
        showlegend=False, bargap=0.35,
        yaxis=dict(visible=False, gridcolor="#26200f"),
        xaxis=dict(gridcolor="rgba(0,0,0,0)", linecolor="rgba(0,0,0,0)"),
    )

    col_txt, col_chart = st.columns([1, 1])
    with col_txt:
        st.markdown(f"""
        <div class="slide-stage" style="min-height:420px;">
            <div class="slide-chapter">Chapitre III · Le planning</div>
            <div class="slide-title">50 jours<br>pour livrer</div>
            <div class="slide-divider"></div>
            <div class="slide-kpi-row" style="flex-direction:column;gap:0.8rem;">
                {_kpi("50 j ouvrés", "Durée projet")}
                {_kpi(f"{_END_DATE.strftime('%-d %b %Y')}", "Date de livraison", "var(--foret)")}
                {_kpi("30 tâches", "Charge totale")}
                {_kpi("13 critiques", "Chemin critique", "var(--rouge)")}
            </div>
            <div class="slide-accent" style="margin-top:1.4rem;">
                <span class="slide-red">13 tâches sur le chemin critique</span> —
                tout retard sur l'une d'elles décale automatiquement la livraison finale.
            </div>
            {_slide_num(4)}
        </div>
        """, unsafe_allow_html=True)
    with col_chart:
        st.markdown("""
        <div class="slide-stage" style="min-height:420px;justify-content:flex-start;">
            <div style="font-family:'Lora',serif;font-size:0.68rem;letter-spacing:0.2em;
                        text-transform:uppercase;color:var(--text-muted);margin-bottom:0.5rem;">
                Tâches & charge par catégorie
            </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)


def _slide_phase(phase_key: str, slide_num: int, chapter: str):
    d    = PHASES[phase_key]
    short = phase_key.split("–")[1].strip() if "–" in phase_key else phase_key
    pct_t = round(d["tasks_done"] / d["tasks_planned"] * 100)
    pct_b = round(d["real_cost"]  / d["budget_total"]  * 100)
    delta = d["days_delta"]
    sign  = "+" if delta > 0 else ""
    delta_col   = "var(--rouge)" if delta > 0 else "var(--foret)"
    savings     = d["budget_total"] - d["real_cost"]
    savings_col = "var(--foret)" if savings >= 0 else "var(--rouge)"
    savings_lbl = f"{'✅ Économie' if savings >= 0 else '⚠ Dépassement'} : {fmt_eur(abs(savings))}"

    risks_html = "".join(_risk_line(r, lvl) for r, lvl in d["risks"])

    # Gauge avancement tâches
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pct_t,
        number={"suffix": "%", "font": {"family": "Playfair Display, serif",
                                         "size": 36, "color": "#f2e8d5"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#26200f", "tickwidth": 1},
            "bar":  {"color": "#c89b3c", "thickness": 0.28},
            "bgcolor": "rgba(0,0,0,0)",
            "bordercolor": "rgba(0,0,0,0)",
            "steps": [
                {"range": [0,  50], "color": "rgba(200,155,60,0.05)"},
                {"range": [50, 80], "color": "rgba(200,155,60,0.09)"},
                {"range": [80,100], "color": "rgba(61,122,92,0.08)"},
            ],
            "threshold": {"line": {"color": "#3d7a5c", "width": 2.5},
                          "thickness": 0.75, "value": 80},
        },
        title={"text": "Tâches complétées",
               "font": {"family": "Lora, serif", "color": "#9c8b6e", "size": 12}},
    ))
    fig_gauge.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", height=200,
        font=dict(family="Lora, Georgia, serif"),
        margin=dict(l=30, r=30, t=30, b=0),
    )

    col_left, col_right = st.columns([3, 2])
    with col_left:
        st.markdown(f"""
        <div class="slide-stage" style="min-height:440px;">
            <div class="slide-chapter">{chapter}</div>
            <div class="slide-title">{short}</div>
            <div style="font-family:'Lora',serif;font-size:0.72rem;color:var(--text-muted);
                        margin-bottom:0.6rem;letter-spacing:0.05em;">
                {d['date_range'][0]} → {d['date_range'][1]}
            </div>
            <div class="slide-divider"></div>
            <div class="slide-kpi-row">
                {_kpi(fmt_eur(d['real_cost']), "Coût réel")}
                {_kpi(f"{pct_b} %", "Budget consommé")}
                {_kpi(f"{d['tasks_done']}/{d['tasks_planned']}", "Tâches")}
                {_kpi(f"{sign}{delta} j", "Écart planning", delta_col)}
            </div>
            <div class="slide-accent" style="margin-top:1.2rem;">
                {savings_lbl}
                {'  ·  ⚠ Coûts non planifiés : ' + fmt_eur(d['unplanned_costs']) if d['unplanned_costs'] else ''}
            </div>
            <div style="margin-top:1rem;">
                <div style="font-family:'Lora',serif;font-size:0.68rem;letter-spacing:0.2em;
                            text-transform:uppercase;color:var(--text-muted);margin-bottom:0.5rem;">
                    Risques identifiés
                </div>
                {risks_html}
            </div>
            {_slide_num(slide_num)}
        </div>
        """, unsafe_allow_html=True)
    with col_right:
        st.markdown("""
        <div class="slide-stage" style="min-height:440px;justify-content:flex-start;">
            <div style="font-family:'Lora',serif;font-size:0.68rem;letter-spacing:0.2em;
                        text-transform:uppercase;color:var(--text-muted);margin-bottom:0;
                        padding-bottom:0.4rem;border-bottom:1px solid var(--border);">
                Avancement des tâches
            </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig_gauge, width="stretch")

        # Barre budget
        budget_fill_w = min(pct_b, 100)
        budget_col = "#3d7a5c" if pct_b <= 95 else "#c89b3c" if pct_b <= 105 else "#c0392b"
        st.markdown(f"""
            <div style="margin-top:0.5rem;">
                <div style="display:flex;justify-content:space-between;
                            font-family:'Lora',serif;font-size:0.75rem;margin-bottom:5px;">
                    <span style="color:var(--text-muted);font-style:italic;">Consommation budgétaire</span>
                    <span style="color:var(--text-primary);font-family:'Playfair Display',serif;
                                 font-weight:700;">{pct_b} %</span>
                </div>
                {progress_bar(budget_fill_w, budget_col, 6)}
                <div style="display:flex;justify-content:space-between;
                            font-family:'Lora',serif;font-size:0.7rem;margin-top:4px;color:var(--text-dim);">
                    <span>{fmt_eur(d['real_cost'])}</span>
                    <span>/ {fmt_eur(d['budget_total'])}</span>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # Répartition RH
        st.markdown("""
            <div style="margin-top:1.2rem;font-family:'Lora',serif;font-size:0.68rem;
                        letter-spacing:0.2em;text-transform:uppercase;color:var(--text-muted);
                        margin-bottom:0.6rem;">RH par membre</div>
        """, unsafe_allow_html=True)
        _RCOLS = {"CDI": "#4a6fa5", "Freelance": "#9b2335", "Alternant": "#3d7a5c", "Stagiaire": "#c89b3c"}
        for rname, rdata in d["resources"].items():
            rt = RESOURCES[rname]["type"]
            rc = _RCOLS[rt]
            rate = round(rdata["consumed"] / rdata["budget"] * 100) if rdata["budget"] else 0
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;'
                f'font-family:\'Lora\',serif;font-size:0.72rem;margin-bottom:2px;">'
                f'<span style="color:var(--text-muted);">{rname.split()[0]}</span>'
                f'<span style="color:var(--text-primary);font-family:\'Playfair Display\',serif;">'
                f'{fmt_eur(rdata["consumed"])}</span></div>'
                + progress_bar(rate, rc, 4),
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)


def _slide_budget():
    total_budget = sum(d["budget_total"]    for d in PHASES.values())
    total_real   = sum(d["real_cost"]       for d in PHASES.values())
    total_unp    = sum(d["unplanned_costs"] for d in PHASES.values())
    total_done   = sum(d["tasks_done"]      for d in PHASES.values())
    total_plan   = sum(d["tasks_planned"]   for d in PHASES.values())
    savings      = total_budget - total_real
    completion   = total_done / total_plan
    ev           = total_budget * completion
    cpi          = round(ev / total_real, 2) if total_real else 1.0
    cpi_col      = "var(--foret)" if cpi >= 1 else "var(--rouge)"

    # Waterfall budget
    phases_short = [k.split("–")[1].strip() for k in PHASES]
    fig_wf = go.Figure(go.Waterfall(
        orientation="v",
        measure=["relative", "relative", "relative", "total"],
        x=[*phases_short, "Total réel"],
        y=[PHASES[k]["real_cost"] for k in PHASES] + [None],
        text=[fmt_eur(PHASES[k]["real_cost"]) for k in PHASES] + [fmt_eur(total_real)],
        textfont=dict(family="Lora, Georgia, serif", size=10),
        connector=dict(line=dict(color="#26200f", dash="dot")),
        decreasing=dict(marker_color="#9b2335"),
        increasing=dict(marker_color="#c89b3c"),
        totals=dict(marker_color="#4a6fa5"),
    ))
    fig_wf.update_layout(
        **_plotly_base(250),
        showlegend=False,
    )

    col_left, col_right = st.columns([2, 3])
    with col_left:
        st.markdown(f"""
        <div class="slide-stage" style="min-height:440px;">
            <div class="slide-chapter">Chapitre VII · Budget global</div>
            <div class="slide-title">86 000 €<br>maîtrisés</div>
            <div class="slide-divider"></div>
            <div class="slide-kpi-row" style="flex-direction:column;gap:1rem;">
                {_kpi(fmt_eur(total_budget), "Budget initial")}
                {_kpi(fmt_eur(total_real),   "Coût réel total")}
                {_kpi(fmt_eur(savings),      "Économies réalisées", "var(--foret)")}
                {_kpi(fmt_eur(total_unp),    "Coûts non planifiés", "var(--rouge)")}
                {_kpi(f"CPI · {cpi:.2f}",   "Performance budgétaire", cpi_col)}
            </div>
            <div class="slide-accent slide-accent-vert" style="margin-top:1.4rem;">
                Un CPI {'supérieur' if cpi >= 1 else 'inférieur'} à 1 indique une gestion
                {'sous' if cpi >= 1 else 'sur'}-budget. <strong>{fmt_eur(savings)}</strong> d'économies
                dégagées malgré {fmt_eur(total_unp)} de coûts imprévus.
            </div>
            {_slide_num(8)}
        </div>
        """, unsafe_allow_html=True)
    with col_right:
        st.markdown("""
        <div class="slide-stage" style="min-height:440px;justify-content:flex-start;">
            <div style="font-family:'Lora',serif;font-size:0.68rem;letter-spacing:0.2em;
                        text-transform:uppercase;color:var(--text-muted);margin-bottom:0.6rem;">
                Coûts réels par phase (waterfall)
            </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig_wf, width="stretch")
        for phase_key, d in PHASES.items():
            short = phase_key.split("–")[1].strip()
            pct   = round(d["real_cost"] / d["budget_total"] * 100)
            col   = "#3d7a5c" if pct <= 100 else "#c0392b"
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;'
                f'font-family:\'Lora\',serif;font-size:0.75rem;margin-bottom:3px;">'
                f'<span style="color:var(--text-muted);font-style:italic;">{short}</span>'
                f'<span style="color:var(--text-primary);font-family:\'Playfair Display\',serif;">'
                f'{fmt_eur(d["real_cost"])}'
                f'<span style="color:var(--text-dim);font-size:0.68rem;font-weight:400;"> / {fmt_eur(d["budget_total"])}</span>'
                f'</span></div>'
                + progress_bar(pct, col, 5),
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)


def _slide_risques():
    all_risks = [r for d in PHASES.values() for r in d["risks"]]
    high = [r for r in all_risks if r[1] == "high"]
    med  = [r for r in all_risks if r[1] == "med"]
    low  = [r for r in all_risks if r[1] == "low"]
    total = len(all_risks)
    score = round(sum({"high": 9, "med": 4, "low": 1}[r[1]] for r in all_risks) / (total * 9) * 100)
    exposure = "Critique" if score >= 70 else ("Modéré" if score >= 40 else "Faible")
    exp_col  = "var(--rouge)" if score >= 70 else ("var(--or)" if score >= 40 else "var(--foret)")

    fig = go.Figure(go.Pie(
        labels=["Critiques", "Modérés", "Faibles"],
        values=[len(high), len(med), len(low)],
        hole=0.62,
        marker=dict(colors=["#c0392b", "#c89b3c", "#3d7a5c"],
                    line=dict(color="#1c1710", width=3)),
        textfont=dict(size=11, family="Lora, Georgia, serif"),
        hovertemplate="<b>%{label}</b> : %{value} (%{percent})<extra></extra>",
    ))
    fig.add_annotation(
        text=f"<b>{score}</b><br>/100",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=20, family="Playfair Display, serif", color="#f2e8d5"),
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Lora, Georgia, serif", color="#9c8b6e"),
        height=270, margin=dict(l=0, r=0, t=10, b=10),
        legend=dict(font=dict(color="#9c8b6e"), orientation="h", y=-0.1),
        showlegend=True,
    )

    col_left, col_right = st.columns([3, 2])
    with col_left:
        risks_html = "".join(_risk_line(r, lvl) for r, lvl in all_risks)
        st.markdown(f"""
        <div class="slide-stage" style="min-height:440px;">
            <div class="slide-chapter">Chapitre VIII · Risques</div>
            <div class="slide-title">{total} risques<br>cartographiés</div>
            <div class="slide-divider"></div>
            <div class="slide-kpi-row" style="margin-bottom:1rem;">
                {_kpi(str(len(high)), "Critiques", "var(--rouge)")}
                {_kpi(str(len(med)),  "Modérés",   "var(--or)")}
                {_kpi(str(len(low)),  "Faibles",   "var(--foret)")}
            </div>
            <div style="max-height:200px;overflow-y:auto;padding-right:4px;">
                {risks_html}
            </div>
            {_slide_num(9)}
        </div>
        """, unsafe_allow_html=True)
    with col_right:
        st.markdown("""
        <div class="slide-stage" style="min-height:440px;justify-content:flex-start;">
            <div style="font-family:'Lora',serif;font-size:0.68rem;letter-spacing:0.2em;
                        text-transform:uppercase;color:var(--text-muted);margin-bottom:0.5rem;">
                Répartition par niveau
            </div>
        """, unsafe_allow_html=True)
        st.plotly_chart(fig, width="stretch")
        st.markdown(f"""
            <div style="text-align:center;margin-top:-0.5rem;">
                <div style="font-family:'Lora',serif;font-size:0.75rem;color:var(--text-muted);">
                    Exposition globale
                </div>
                <div style="font-family:'Playfair Display',serif;font-size:2rem;
                            font-weight:700;color:{exp_col};">{exposure}</div>
                <div style="font-family:'Lora',serif;font-size:0.82rem;
                            color:var(--text-muted);font-style:italic;margin-top:4px;">
                    Score pondéré : {score} / 100
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


def _slide_bilan():
    total_budget = sum(d["budget_total"] for d in PHASES.values())
    total_real   = sum(d["real_cost"]    for d in PHASES.values())
    total_done   = sum(d["tasks_done"]   for d in PHASES.values())
    total_plan   = sum(d["tasks_planned"]for d in PHASES.values())
    savings      = total_budget - total_real
    pct_tasks    = round(total_done / total_plan * 100)
    pct_fl       = round(_FL_COST / _TOTAL_COST * 100)

    lessons = [
        ("var(--foret)", "✓", "Livraison dans les délais — 50 jours ouvrés tenus"),
        ("var(--foret)", "✓", f"Budget maîtrisé — {fmt_eur(savings)} d'économies"),
        ("var(--foret)", "✓", f"{pct_tasks} % des tâches complétées à la livraison"),
        ("var(--or)",    "⚠", "Intégration Stripe plus complexe que prévue"),
        ("var(--or)",    "⚠", f"Freelance = {pct_fl} % du coût RH — dépendance forte"),
        ("var(--rouge)", "→", "Pour V2 : diversifier l'équipe backend (CDI ou 2e freelance)"),
    ]
    lessons_html = "".join(
        f'<div style="display:flex;align-items:center;gap:10px;padding:0.45rem 0;'
        f'border-bottom:1px solid var(--border);font-family:\'Lora\',serif;font-size:0.84rem;">'
        f'<span style="color:{col};font-weight:700;font-size:1rem;min-width:16px;">{icon}</span>'
        f'<span style="color:var(--text-primary);">{txt}</span>'
        f'</div>'
        for col, icon, txt in lessons
    )

    st.markdown(f"""
    <div class="slide-stage slide-stage-cover" style="text-align:center;align-items:center;min-height:500px;">
        <div class="slide-chapter" style="text-align:center;">Épilogue · Bilan du projet</div>
        <div class="slide-title slide-title-xl" style="text-align:center;">
            MVP livré.<br><span class="slide-hl">Mission accomplie.</span>
        </div>
        <div style="width:60px;height:2px;background:var(--or);margin:1rem auto 1.5rem;border-radius:1px;"></div>
        <div class="slide-kpi-row" style="justify-content:center;flex-wrap:wrap;gap:3rem;">
            {_kpi("50 j", "Durée réelle")}
            {_kpi(f"{pct_tasks} %", "Tâches complétées", "var(--foret)")}
            {_kpi(fmt_eur(total_real), "Coût total")}
            {_kpi(fmt_eur(savings), "Économisés", "var(--foret)")}
        </div>
        <div class="slide-narrative" style="text-align:left;max-width:640px;margin:1.8rem auto 0;">
            {lessons_html}
        </div>
        {_slide_num(10)}
    </div>
    """, unsafe_allow_html=True)


# ── Rendu navigation ───────────────────────────────────────────────────────────

def _navigation(idx: int) -> int:
    pct = round((idx + 1) / TOTAL_SLIDES * 100)
    dots_html = "".join(
        f'<span class="slide-dot{"" if i != idx else " slide-dot-active"}"></span>'
        for i in range(TOTAL_SLIDES)
    )
    st.markdown(f"""
    <div class="slide-progress-wrap">
        <div class="slide-progress-track">
            <div class="slide-progress-fill" style="width:{pct}%;"></div>
        </div>
        <div class="slide-dots">{dots_html}</div>
    </div>
    """, unsafe_allow_html=True)

    c_prev, c_mid, c_next = st.columns([1, 4, 1])
    with c_prev:
        if st.button("← Précédent", disabled=(idx == 0), use_container_width=True):
            idx -= 1
    with c_mid:
        st.markdown(
            f'<div style="text-align:center;font-family:\'Lora\',serif;'
            f'font-size:0.75rem;color:var(--text-muted);padding-top:0.5rem;">'
            f'Diapositive {idx + 1} sur {TOTAL_SLIDES}</div>',
            unsafe_allow_html=True,
        )
    with c_next:
        if st.button("Suivant →", disabled=(idx == TOTAL_SLIDES - 1), use_container_width=True):
            idx += 1
    return idx


# ── Point d'entrée ─────────────────────────────────────────────────────────────

def render_diaporama() -> None:
    st.markdown(_SLIDE_CSS, unsafe_allow_html=True)

    if "slide_idx" not in st.session_state:
        st.session_state.slide_idx = 0

    # Navigation en haut
    st.session_state.slide_idx = _navigation(st.session_state.slide_idx)
    idx = st.session_state.slide_idx

    st.markdown("<br>", unsafe_allow_html=True)

    # Dispatch des slides
    if   idx == 0: _slide_cover()
    elif idx == 1: _slide_concept()
    elif idx == 2: _slide_equipe()
    elif idx == 3: _slide_planning()
    elif idx == 4: _slide_phase("Phase 1 – Cadrage & Maquettage",       5, "Chapitre IV · Phase 1")
    elif idx == 5: _slide_phase("Phase 2 – Développement",              6, "Chapitre V · Phase 2")
    elif idx == 6: _slide_phase("Phase 3 – Tests & Mise en Production", 7, "Chapitre VI · Phase 3")
    elif idx == 7: _slide_budget()
    elif idx == 8: _slide_risques()
    elif idx == 9: _slide_bilan()
