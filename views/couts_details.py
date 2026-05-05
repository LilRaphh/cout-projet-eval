import plotly.graph_objects as go
import streamlit as st

from data.costs import (
    FORMATION,
    INFRASTRUCTURE,
    LICENSES,
    RESOURCES_DETAIL,
    UNPLANNED,
)
from utils.formatting import fmt_eur, kpi_card, progress_bar, section_title, stat_row

# ── Helpers locaux ────────────────────────────────────────────────────────────
_CAT_COLORS = {
    "Design": "#c04a7a", "Dev": "#9b2335", "Gestion de projet": "#4a6fa5",
    "Communication": "#7d5a8a", "Paiement": "#3d7a5c", "Monitoring": "#c89b3c",
    "QA": "#c0392b", "Déploiement": "#9c8b6e", "Build": "#4a6fa5",
}
_INF_COLORS = {
    "Hébergement": "#4a6fa5", "Base de données": "#9b2335", "Cache": "#7d5a8a",
    "Stockage": "#3d7a5c", "API externe": "#c0392b", "Notifications": "#3d7a5c",
    "Email": "#c89b3c", "Monitoring": "#c89b3c", "DNS": "#9c8b6e",
    "Build": "#4a6fa5",
}

def _cost_row(cols_html: list[str]) -> str:
    cells = "".join(
        f'<td style="padding:0.5rem 0.75rem; color:{c}; font-size:0.8rem; border-bottom:1px solid var(--border);">{t}</td>'
        for t, c in cols_html
    )
    return f"<tr>{cells}</tr>"

def _table(headers: list[str], rows: list[str]) -> str:
    ths = "".join(
        f'<th style="padding:0.5rem 0.75rem; color:var(--text-muted); font-size:0.68rem; '
        f'letter-spacing:0.1em; text-transform:uppercase; border-bottom:1px solid var(--border-strong); '
        f'font-family:Lora,Georgia,serif; font-weight:600; text-align:left;">{h}</th>'
        for h in headers
    )
    body = "".join(rows)
    return f"""
    <div style="overflow-x:auto; margin-bottom:1.5rem;">
    <table style="width:100%; border-collapse:collapse; font-family:Lora,Georgia,serif;">
        <thead><tr style="background:var(--bg-elevated);">{ths}</tr></thead>
        <tbody>{body}</tbody>
    </table>
    </div>
    """

def _badge(text: str, color: str) -> str:
    return (
        f'<span style="background:{color}22; color:{color}; border:1px solid {color}44; '
        f'padding:2px 8px; border-radius:2px; font-size:0.65rem; font-weight:700; '
        f'letter-spacing:0.07em; font-family:Lora,Georgia,serif;">{text}</span>'
    )


# ── Vue principale ─────────────────────────────────────────────────────────────
def render_couts_details() -> None:
    st.markdown(section_title("🔍 Coûts Détaillés", "#c89b3c"), unsafe_allow_html=True)

    # ── Totaux globaux ─────────────────────────────────────────────────────────
    total_rh = sum(
        info["tjm"] * sum(info["jours"].values())
        for info in RESOURCES_DETAIL.values()
    )
    total_licences = sum(
        lic["prix_mois"] * lic["utilisateurs"] * lic["duree_mois"]
        for lic in LICENSES
    )
    total_infra = sum(
        inf["cout_mois"] * len(inf["phases"]) * 2
        for inf in INFRASTRUCTURE
    )
    total_formation = sum(f["cout"] for f in FORMATION)
    total_imprevu   = sum(u["cout"] for u in UNPLANNED)
    total_global    = total_rh + total_licences + total_infra + total_formation + total_imprevu

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.markdown(kpi_card("Ressources Humaines", fmt_eur(total_rh),
            delta_text=f"{round(total_rh/total_global*100)} % du total",
            delta_type="neu", accent="#4a6fa5",
            pct=total_rh/total_global*100), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi_card("Licences logicielles", fmt_eur(total_licences),
            delta_text=f"{round(total_licences/total_global*100)} % du total",
            delta_type="neu", accent="#7d5a8a",
            pct=total_licences/total_global*100), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi_card("Infrastructure & APIs", fmt_eur(total_infra),
            delta_text=f"{round(total_infra/total_global*100)} % du total",
            delta_type="neu", accent="#9b2335",
            pct=total_infra/total_global*100), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi_card("Formation & divers", fmt_eur(total_formation),
            delta_text=f"{round(total_formation/total_global*100)} % du total",
            delta_type="pos", accent="#3d7a5c",
            pct=total_formation/total_global*100), unsafe_allow_html=True)
    with c5:
        st.markdown(kpi_card("Imprévus", fmt_eur(total_imprevu),
            delta_text=f"{round(total_imprevu/total_global*100)} % du total",
            delta_type="neg", accent="#c0392b",
            pct=total_imprevu/total_global*100), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Onglets ────────────────────────────────────────────────────────────────
    tab_rh, tab_lic, tab_infra, tab_form, tab_synth = st.tabs([
        "👥 Ressources Humaines",
        "📦 Licences",
        "☁️ Infrastructure & APIs",
        "🎓 Formation & Imprévus",
        "📊 Synthèse",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 1 – RH
    # ══════════════════════════════════════════════════════════════════════════
    with tab_rh:
        st.markdown(section_title("Tarifs journaliers & jours alloués", "#4a6fa5"),
                    unsafe_allow_html=True)

        # Tableau détaillé
        headers = ["Ressource", "Type", "TJM", "Phase 1", "Phase 2", "Phase 3",
                   "Total jours", "Coût total", ""]
        rows = []
        for name, info in RESOURCES_DETAIL.items():
            j1 = info["jours"]["Phase 1"]
            j2 = info["jours"]["Phase 2"]
            j3 = info["jours"]["Phase 3"]
            total_j = j1 + j2 + j3
            cout    = info["tjm"] * total_j
            color   = info["color"]
            type_badge = _badge(info["type"], color)
            rows.append(_cost_row([
                (f'<span style="color:{color}; font-weight:600;">{name}</span>', "var(--text-primary)"),
                (type_badge,                   "var(--text-primary)"),
                (f'<b>{fmt_eur(info["tjm"])}/j</b>', color),
                (f'{j1} j · {fmt_eur(info["tjm"]*j1)}', "var(--text-muted)"),
                (f'{j2} j · {fmt_eur(info["tjm"]*j2)}', "var(--text-muted)"),
                (f'{j3} j · {fmt_eur(info["tjm"]*j3)}', "var(--text-muted)"),
                (f'<b>{total_j} j</b>',        "var(--text-primary)"),
                (f'<b>{fmt_eur(cout)}</b>',    color),
                (f'<span style="font-size:0.7rem; color:var(--text-dim);">{info["note"]}</span>', "var(--text-primary)"),
            ]))
        # ligne total
        total_j_all = sum(sum(i["jours"].values()) for i in RESOURCES_DETAIL.values())
        rows.append(_cost_row([
            ('<b>TOTAL RH</b>', "var(--text-primary)"),
            ("", ""), ("", ""), ("", ""), ("", ""), ("", ""),
            (f'<b>{total_j_all} j</b>', "var(--or, #c89b3c)"),
            (f'<b>{fmt_eur(total_rh)}</b>', "#c89b3c"),
            ("", ""),
        ]))
        st.markdown(_table(headers, rows), unsafe_allow_html=True)

        # Graphique
        st.markdown(section_title("Répartition du coût RH par ressource & phase", "#4a6fa5"),
                    unsafe_allow_html=True)
        names  = list(RESOURCES_DETAIL.keys())
        colors = [v["color"] for v in RESOURCES_DETAIL.values()]

        fig = go.Figure()
        for phase, opacity in [("Phase 1", 0.45), ("Phase 2", 0.85), ("Phase 3", 0.65)]:
            fig.add_trace(go.Bar(
                name=phase,
                x=names,
                y=[RESOURCES_DETAIL[n]["tjm"] * RESOURCES_DETAIL[n]["jours"][phase] for n in names],
                marker_color=[v["color"] for v in RESOURCES_DETAIL.values()],
                opacity=opacity,
                text=[fmt_eur(RESOURCES_DETAIL[n]["tjm"] * RESOURCES_DETAIL[n]["jours"][phase]) for n in names],
                textposition="inside",
                textfont=dict(size=9, color="#f2e8d5"),
            ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Lora, Georgia, serif", color="#9c8b6e"),
            barmode="stack", height=320,
            margin=dict(l=10, r=10, t=20, b=10),
            legend=dict(orientation="h", y=-0.18, font=dict(color="#9c8b6e")),
            xaxis=dict(gridcolor="#26200f"), yaxis=dict(gridcolor="#26200f"),
        )
        st.plotly_chart(fig, width="stretch")

        # TJM comparatif
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(section_title("TJM comparatif", "#4a6fa5"), unsafe_allow_html=True)
            max_tjm = max(v["tjm"] for v in RESOURCES_DETAIL.values())
            for name, info in RESOURCES_DETAIL.items():
                pct = info["tjm"] / max_tjm * 100
                st.markdown(f"""
                <div style="margin-bottom:1rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-bottom:4px;">
                        <span style="color:var(--text-muted);">{name}</span>
                        <span style="color:{info['color']}; font-weight:700; font-family:'Playfair Display',serif;">
                            {fmt_eur(info['tjm'])}<span style="font-size:0.68rem; color:var(--text-dim);">/jour</span>
                        </span>
                    </div>
                    {progress_bar(pct, info['color'], 7)}
                    <div style="font-size:0.68rem; color:var(--text-dim); margin-top:2px;">{info['type']}</div>
                </div>
                """, unsafe_allow_html=True)
        with col_b:
            st.markdown(section_title("Synthèse RH", "#4a6fa5"), unsafe_allow_html=True)
            tjm_moy = round(sum(v["tjm"] for v in RESOURCES_DETAIL.values()) / len(RESOURCES_DETAIL))
            tjm_pond = round(total_rh / total_j_all)
            st.markdown(
                stat_row("TJM moyen (arithmétique)", fmt_eur(tjm_moy) + "/j") +
                stat_row("TJM moyen (pondéré par jours)", fmt_eur(tjm_pond) + "/j") +
                stat_row("Total jours facturés", f"{total_j_all} j") +
                stat_row("Coût RH total", fmt_eur(total_rh)) +
                stat_row("Part dans budget global", f"{round(total_rh/total_global*100)} %") +
                stat_row("Ressource la + coûteuse", "Freelance Backend") +
                stat_row("Ressource la + chargée", "Alternant Mobile (47 j)"),
                unsafe_allow_html=True,
            )

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 2 – LICENCES
    # ══════════════════════════════════════════════════════════════════════════
    with tab_lic:
        st.markdown(section_title("Licences logicielles — détail complet", "#7d5a8a"),
                    unsafe_allow_html=True)

        headers = ["Outil", "Catégorie", "Plan", "Prix/mois", "Utilisateurs",
                   "Durée", "Coût total", "Notes"]
        rows = []
        for lic in sorted(LICENSES, key=lambda x: -x["prix_mois"] * x["utilisateurs"] * x["duree_mois"]):
            cout = lic["prix_mois"] * lic["utilisateurs"] * lic["duree_mois"]
            cat_color = _CAT_COLORS.get(lic["categorie"], "#9c8b6e")
            rows.append(_cost_row([
                (f'<b style="color:var(--text-primary);">{lic["outil"]}</b>', "var(--text-primary)"),
                (_badge(lic["categorie"], cat_color),  "var(--text-primary)"),
                (lic["plan"],                          "var(--text-muted)"),
                (f'{fmt_eur(lic["prix_mois"])}/mois'  if lic["prix_mois"] > 0 else "Gratuit",
                 "#c89b3c" if lic["prix_mois"] > 0 else "#3d7a5c"),
                (f'{lic["utilisateurs"]} siège(s)',    "var(--text-muted)"),
                (f'{lic["duree_mois"]} mois',         "var(--text-muted)"),
                (f'<b>{fmt_eur(cout)}</b>' if cout > 0 else '<b style="color:#3d7a5c;">0 €</b>',
                 "#c89b3c" if cout > 0 else "#3d7a5c"),
                (f'<span style="font-size:0.7rem; color:var(--text-dim);">{lic["note"]}</span>',
                 "var(--text-primary)"),
            ]))
        # total
        rows.append(_cost_row([
            ('<b>TOTAL LICENCES</b>', "var(--text-primary)"),
            ("", ""), ("", ""), ("", ""), ("", ""), ("", ""),
            (f'<b>{fmt_eur(total_licences)}</b>', "#c89b3c"),
            ("", ""),
        ]))
        st.markdown(_table(headers, rows), unsafe_allow_html=True)

        # Donut par catégorie
        col_a, col_b = st.columns([3, 2])
        with col_a:
            st.markdown(section_title("Coût par catégorie de licence", "#7d5a8a"),
                        unsafe_allow_html=True)
            cat_totals: dict[str, float] = {}
            for lic in LICENSES:
                cout = lic["prix_mois"] * lic["utilisateurs"] * lic["duree_mois"]
                cat_totals[lic["categorie"]] = cat_totals.get(lic["categorie"], 0) + cout
            cat_totals = {k: v for k, v in cat_totals.items() if v > 0}

            fig_d = go.Figure(go.Pie(
                labels=list(cat_totals.keys()),
                values=list(cat_totals.values()),
                hole=0.55,
                marker=dict(
                    colors=[_CAT_COLORS.get(c, "#9c8b6e") for c in cat_totals],
                    line=dict(color="#130f08", width=3),
                ),
                textfont=dict(size=11, color="#f2e8d5"),
                hovertemplate="<b>%{label}</b><br>%{value:.0f} €<extra></extra>",
            ))
            fig_d.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", height=280,
                font=dict(family="Lora, Georgia, serif", color="#9c8b6e"),
                margin=dict(l=0, r=0, t=10, b=0),
                legend=dict(font=dict(color="#b8a48a"), orientation="v"),
            )
            st.plotly_chart(fig_d, width="stretch")
        with col_b:
            st.markdown(section_title("Synthèse licences", "#7d5a8a"), unsafe_allow_html=True)
            for cat, total in sorted(cat_totals.items(), key=lambda x: -x[1]):
                color = _CAT_COLORS.get(cat, "#9c8b6e")
                pct   = total / total_licences * 100 if total_licences else 0
                st.markdown(f"""
                <div style="margin-bottom:0.9rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.8rem; margin-bottom:3px;">
                        <span style="color:{color};">{cat}</span>
                        <span style="color:var(--text-primary); font-weight:600;">{fmt_eur(total)}</span>
                    </div>
                    {progress_bar(pct, color, 5)}
                </div>
                """, unsafe_allow_html=True)
            st.markdown(
                stat_row("Outils facturés", str(sum(1 for l in LICENSES if l["prix_mois"] > 0))) +
                stat_row("Outils gratuits", str(sum(1 for l in LICENSES if l["prix_mois"] == 0))) +
                stat_row("Coût moyen / outil", fmt_eur(total_licences / max(1, sum(1 for l in LICENSES if l["prix_mois"] > 0)))),
                unsafe_allow_html=True,
            )

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 3 – INFRASTRUCTURE & APIs
    # ══════════════════════════════════════════════════════════════════════════
    with tab_infra:
        st.markdown(section_title("Infrastructure cloud & APIs tierces", "#9b2335"),
                    unsafe_allow_html=True)

        headers = ["Service", "Fournisseur", "Catégorie", "Coût/mois", "Phases", "Coût estimé", "Notes"]
        rows = []
        for inf in sorted(INFRASTRUCTURE, key=lambda x: -x["cout_mois"] * len(x["phases"])):
            cout_est = inf["cout_mois"] * len(inf["phases"]) * 2
            cat_color = _INF_COLORS.get(inf["categorie"], "#9c8b6e")
            phases_str = " · ".join(f'P{p[-1]}' for p in inf["phases"])
            rows.append(_cost_row([
                (f'<b style="color:var(--text-primary);">{inf["service"]}</b>', "var(--text-primary)"),
                (inf["fournisseur"], "var(--text-muted)"),
                (_badge(inf["categorie"], cat_color), "var(--text-primary)"),
                (f'{fmt_eur(inf["cout_mois"])}/mois' if inf["cout_mois"] > 0 else "Gratuit",
                 "#c89b3c" if inf["cout_mois"] > 0 else "#3d7a5c"),
                (phases_str, "var(--text-muted)"),
                (f'<b>{fmt_eur(cout_est)}</b>' if cout_est > 0 else '<b style="color:#3d7a5c;">0 €</b>',
                 "#c89b3c" if cout_est > 0 else "#3d7a5c"),
                (f'<span style="font-size:0.7rem; color:var(--text-dim);">{inf["note"]}</span>',
                 "var(--text-primary)"),
            ]))
        rows.append(_cost_row([
            ('<b>TOTAL INFRA</b>', "var(--text-primary)"),
            ("", ""), ("", ""), ("", ""), ("", ""),
            (f'<b>{fmt_eur(total_infra)}</b>', "#c89b3c"),
            ("", ""),
        ]))
        st.markdown(_table(headers, rows), unsafe_allow_html=True)

        # Graphique barres horizontales
        col_a, col_b = st.columns([3, 2])
        with col_a:
            st.markdown(section_title("Coût estimé par service", "#9b2335"), unsafe_allow_html=True)
            sorted_inf = sorted(INFRASTRUCTURE, key=lambda x: x["cout_mois"] * len(x["phases"]) * 2)
            service_names = [i["service"].split("(")[0].strip() for i in sorted_inf]
            service_costs = [i["cout_mois"] * len(i["phases"]) * 2 for i in sorted_inf]
            service_colors = [_INF_COLORS.get(i["categorie"], "#9c8b6e") for i in sorted_inf]

            fig_b = go.Figure(go.Bar(
                x=service_costs, y=service_names,
                orientation="h",
                marker_color=service_colors, marker_line_width=0,
                text=[fmt_eur(c) if c > 0 else "Gratuit" for c in service_costs],
                textposition="outside",
                textfont=dict(size=9, color="#9c8b6e"),
            ))
            fig_b.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Lora, Georgia, serif", color="#9c8b6e"),
                height=380, margin=dict(l=10, r=80, t=10, b=10),
                xaxis=dict(gridcolor="#26200f", tickformat=",.0f"),
                yaxis=dict(gridcolor="rgba(0,0,0,0)", tickfont=dict(size=10)),
            )
            st.plotly_chart(fig_b, width="stretch")

        with col_b:
            st.markdown(section_title("Répartition par catégorie", "#9b2335"), unsafe_allow_html=True)
            cat_inf: dict[str, float] = {}
            for inf in INFRASTRUCTURE:
                c = inf["cout_mois"] * len(inf["phases"]) * 2
                cat_inf[inf["categorie"]] = cat_inf.get(inf["categorie"], 0) + c

            for cat, total in sorted(cat_inf.items(), key=lambda x: -x[1]):
                if total == 0:
                    continue
                color = _INF_COLORS.get(cat, "#9c8b6e")
                pct = total / total_infra * 100 if total_infra else 0
                st.markdown(f"""
                <div style="margin-bottom:0.9rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.8rem; margin-bottom:3px;">
                        <span style="color:{color};">{cat}</span>
                        <span style="color:var(--text-primary); font-weight:600;">{fmt_eur(total)}</span>
                    </div>
                    {progress_bar(pct, color, 5)}
                </div>
                """, unsafe_allow_html=True)

            # Alerte Google Maps
            st.markdown("""
            <div class="info-box" style="margin-top:1rem;">
                ⚠️ <b>Risque Google Maps</b> : le quota est estimé à 10 k req/mois.
                Tout dépassement est facturé 0,005 $/req supplémentaire.
                Envisager un plafond de dépenses GCP.
            </div>
            """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 4 – FORMATION & IMPRÉVUS
    # ══════════════════════════════════════════════════════════════════════════
    with tab_form:
        col_f, col_u = st.columns([1, 1])

        with col_f:
            st.markdown(section_title("Formation & montée en compétences", "#3d7a5c"),
                        unsafe_allow_html=True)
            headers_f = ["Intitulé", "Bénéficiaire", "Phase", "Coût"]
            rows_f = []
            for f in sorted(FORMATION, key=lambda x: -x["cout"]):
                rows_f.append(_cost_row([
                    (f'<b>{f["intitule"]}</b>', "var(--text-primary)"),
                    (f["destinataire"], "var(--text-muted)"),
                    (_badge(f["phase"], "#3d7a5c"), "var(--text-primary)"),
                    (f'<b>{fmt_eur(f["cout"])}</b>', "#c89b3c"),
                ]))
            rows_f.append(_cost_row([
                ('<b>TOTAL</b>', "var(--text-primary)"),
                ("", ""), ("", ""),
                (f'<b>{fmt_eur(total_formation)}</b>', "#c89b3c"),
            ]))
            st.markdown(_table(headers_f, rows_f), unsafe_allow_html=True)

            for f in FORMATION:
                st.markdown(f"""
                <div style="font-size:0.72rem; color:var(--text-dim); margin-bottom:0.3rem;">
                    <span style="color:var(--text-muted);">{f['intitule']}</span> —
                    {f['note']}
                </div>
                """, unsafe_allow_html=True)

        with col_u:
            st.markdown(section_title("Coûts non planifiés (imprévus)", "#c0392b"),
                        unsafe_allow_html=True)
            headers_u = ["Libellé", "Phase", "Coût", "Cause"]
            rows_u = []
            phase_colors = {"Phase 1": "#c89b3c", "Phase 2": "#9b2335", "Phase 3": "#3d7a5c"}
            for u in sorted(UNPLANNED, key=lambda x: -x["cout"]):
                rows_u.append(_cost_row([
                    (f'<b>{u["libelle"]}</b>', "var(--text-primary)"),
                    (_badge(u["phase"], phase_colors.get(u["phase"], "#9c8b6e")), "var(--text-primary)"),
                    (f'<b style="color:#c0392b;">{fmt_eur(u["cout"])}</b>', "var(--text-primary)"),
                    (f'<span style="font-size:0.7rem; color:var(--text-dim);">{u["cause"]}</span>',
                     "var(--text-primary)"),
                ]))
            rows_u.append(_cost_row([
                ('<b>TOTAL IMPRÉVUS</b>', "var(--text-primary)"),
                ("", ""),
                (f'<b style="color:#c0392b;">{fmt_eur(total_imprevu)}</b>', "var(--text-primary)"),
                ("", ""),
            ]))
            st.markdown(_table(headers_u, rows_u), unsafe_allow_html=True)

            pct_imprevu = round(total_imprevu / total_global * 100, 1)
            color_imp = "#c0392b" if pct_imprevu > 10 else ("#c89b3c" if pct_imprevu > 5 else "#3d7a5c")
            st.markdown(
                stat_row("Total imprévus", fmt_eur(total_imprevu)) +
                stat_row("% budget global", f"{pct_imprevu} %") +
                stat_row("Seuil recommandé", "< 10 %") +
                stat_row("Statut", "⚠️ Élevé" if pct_imprevu > 10 else "✅ Acceptable"),
                unsafe_allow_html=True,
            )

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 5 – SYNTHÈSE
    # ══════════════════════════════════════════════════════════════════════════
    with tab_synth:
        st.markdown(section_title("Ventilation complète des coûts projet", "#c89b3c"),
                    unsafe_allow_html=True)

        col_a, col_b = st.columns([3, 2])
        with col_a:
            categories = ["RH", "Infrastructure", "Licences", "Formation", "Imprévus"]
            totaux     = [total_rh, total_infra, total_licences, total_formation, total_imprevu]
            colors_s   = ["#4a6fa5", "#9b2335", "#7d5a8a", "#3d7a5c", "#c0392b"]

            fig_wf = go.Figure(go.Waterfall(
                orientation="v",
                measure=["relative"] * 5 + ["total"],
                x=categories + ["TOTAL"],
                y=totaux + [0],
                text=[fmt_eur(v) for v in totaux] + [fmt_eur(sum(totaux))],
                textposition="outside",
                textfont=dict(size=10, color="#f2e8d5"),
                connector=dict(line=dict(color="rgba(200,155,60,0.2)", width=1)),
                increasing=dict(marker=dict(color="#4a6fa5")),
                totals=dict(marker=dict(color="#c89b3c")),
                hovertemplate="<b>%{x}</b><br>%{y:,.0f} €<extra></extra>",
            ))
            fig_wf.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Lora, Georgia, serif", color="#9c8b6e"),
                height=360, showlegend=False,
                margin=dict(l=10, r=10, t=30, b=10),
                xaxis=dict(gridcolor="#26200f"),
                yaxis=dict(gridcolor="#26200f"),
            )
            st.plotly_chart(fig_wf, width="stretch")

        with col_b:
            st.markdown(section_title("Tableau de synthèse", "#c89b3c"), unsafe_allow_html=True)
            for cat, total, color in zip(categories, totaux, colors_s):
                pct = total / total_global * 100
                st.markdown(f"""
                <div style="margin-bottom:1rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.82rem; margin-bottom:4px;">
                        <span style="color:{color}; font-weight:600;">{cat}</span>
                        <span style="color:var(--text-primary); font-weight:700;
                              font-family:'Playfair Display',serif;">{fmt_eur(total)}</span>
                    </div>
                    {progress_bar(pct, color, 6)}
                    <div style="text-align:right; font-size:0.68rem; color:var(--text-dim); margin-top:2px;">
                        {pct:.1f} % du coût total
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                stat_row("Coût total projet", fmt_eur(total_global)) +
                stat_row("Dont RH (part humaine)", f"{round(total_rh/total_global*100)} %") +
                stat_row("Dont technique (infra+lic)", fmt_eur(total_infra + total_licences)) +
                stat_row("Imprévus / total", f"{round(total_imprevu/total_global*100)} %"),
                unsafe_allow_html=True,
            )
