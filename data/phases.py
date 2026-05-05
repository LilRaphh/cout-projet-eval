PHASES = {
    "Phase 1 – Cadrage & Maquettage": {
        "label": "p1",
        "emoji": "🔭",
        "date_range": ("2025-01-06", "2025-01-31"),
        "budget_total": 14_000,
        "budget_rh": 10_200,
        "tasks_planned": 7,
        "tasks_done": 6,
        "tasks_on_time": 5,
        "days_delta": -2,
        "unplanned_costs": 1_200,
        "real_cost": 11_800,
        "risks": [
            ("Maquettes UX refusées par le CEO (3 itérations)", "high"),
            ("Retard spécifications fonctionnelles MOA",         "med"),
            ("Choix du framework mobile (React Native vs Flutter)", "low"),
        ],
        "resources": {
            "Chef de Projet":    {"budget": 4_200,  "consumed": 3_600,  "mood": 4, "tasks": 2},
            "Freelance Backend": {"budget": 3_750,  "consumed": 3_750,  "mood": 4, "tasks": 1},
            "Alternant Mobile":  {"budget": 1_000,  "consumed": 600,    "mood": 5, "tasks": 0},
            "Stagiaire QA/UX":  {"budget": 2_100,  "consumed": 1_900,  "mood": 5, "tasks": 4},
        },
    },
    "Phase 2 – Développement": {
        "label": "p2",
        "emoji": "⚙️",
        "date_range": ("2025-02-03", "2025-05-09"),
        "budget_total": 52_000,
        "budget_rh": 37_300,
        "tasks_planned": 17,
        "tasks_done": 14,
        "tasks_on_time": 10,
        "days_delta": 5,
        "unplanned_costs": 7_200,
        "real_cost": 46_000,
        "risks": [
            ("Surcoût API Google Maps (quota dépassé)",                   "high"),
            ("Complexité intégration Stripe + conformité PCI-DSS",        "high"),
            ("Turnover : le freelance pose 10 jours de congés imprévus",  "med"),
            ("Retard alternant sur les écrans de paiement",               "med"),
            ("Performance scan ISBN sur appareils Android bas de gamme",  "low"),
        ],
        "resources": {
            "Chef de Projet":    {"budget": 6_000,  "consumed": 5_800,  "mood": 3, "tasks": 2},
            "Freelance Backend": {"budget": 24_750, "consumed": 26_250, "mood": 3, "tasks": 7},
            "Alternant Mobile":  {"budget": 7_000,  "consumed": 7_500,  "mood": 3, "tasks": 10},
            "Stagiaire QA/UX":  {"budget": 1_500,  "consumed": 1_350,  "mood": 4, "tasks": 2},
        },
    },
    "Phase 3 – Tests & Mise en Production": {
        "label": "p3",
        "emoji": "🚀",
        "date_range": ("2025-05-12", "2025-06-20"),
        "budget_total": 20_000,
        "budget_rh": 13_800,
        "tasks_planned": 6,
        "tasks_done": 5,
        "tasks_on_time": 5,
        "days_delta": 2,
        "unplanned_costs": 2_400,
        "real_cost": 17_500,
        "risks": [
            ("Refus App Store (règle 4.2 – contenu insuffisant)",         "med"),
            ("Bug critique paiement découvert en beta test",              "med"),
            ("Formation utilisateurs insuffisante avant lancement",       "low"),
        ],
        "resources": {
            "Chef de Projet":    {"budget": 4_800,  "consumed": 4_500,  "mood": 4, "tasks": 3},
            "Freelance Backend": {"budget": 4_500,  "consumed": 4_200,  "mood": 4, "tasks": 2},
            "Alternant Mobile":  {"budget": 1_200,  "consumed": 1_100,  "mood": 4, "tasks": 2},
            "Stagiaire QA/UX":  {"budget": 2_550,  "consumed": 2_400,  "mood": 4, "tasks": 4},
        },
    },
}

THEMES = {
    "🗓️ Gantt Interactif":      "gantt",
    "🌍 Vue Globale":           "global",
    "📊 Avancement des Tâches": "avancement",
    "💰 Suivi Budgétaire":      "budget",
    "👥 Ressources Humaines":   "ressources",
    "⚠️  Risques & Alertes":    "risques",
    "🔍 Coûts Détaillés":       "couts",
    "🎭 Diaporama":             "diaporama",
}

MOOD_EMOJI  = {1: "😡", 2: "😟", 3: "😐", 4: "😊", 5: "🤩"}
MOOD_LABEL  = {1: "Très mauvaise", 2: "Difficile", 3: "Correcte", 4: "Bonne", 5: "Excellente"}
MOOD_COLOR  = {1: "#c0392b", 2: "#c89b3c", 3: "#c89b3c", 4: "#3d7a5c", 5: "#7d5a8a"}

PHASE_COLORS = {
    "Phase 1 – Cadrage & Maquettage":       "#c89b3c",
    "Phase 2 – Développement":              "#9b2335",
    "Phase 3 – Tests & Mise en Production": "#3d7a5c",
}

PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Lora, Georgia, serif", color="#9c8b6e", size=12),
    margin=dict(l=10, r=10, t=35, b=10),
    xaxis=dict(gridcolor="#26200f", linecolor="#26200f", tickcolor="#9c8b6e"),
    yaxis=dict(gridcolor="#26200f", linecolor="#26200f", tickcolor="#9c8b6e"),
)
