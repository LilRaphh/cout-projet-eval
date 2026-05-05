from datetime import date

PROJECT_START = date(2025, 1, 6)

RESOURCES = {
    "Chef de Projet":    {"tjm": 600, "type": "CDI",       "color": "#4a6fa5"},
    "Freelance Backend": {"tjm": 750, "type": "Freelance",  "color": "#9b2335"},
    "Alternant Mobile":  {"tjm": 200, "type": "Alternant",  "color": "#3d7a5c"},
    "Stagiaire QA/UX":  {"tjm": 150, "type": "Stagiaire",  "color": "#c89b3c"},
}

TASK_CATEGORIES = {
    "Cadrage":   "#9c8b6e",
    "Design":    "#c04a7a",
    "Backend":   "#9b2335",
    "Mobile":    "#3d7a5c",
    "QA":        "#c0392b",
    "Livraison": "#4a6fa5",
}

CATEGORY_ORDER = ["Cadrage", "Design", "Backend", "Mobile", "QA", "Livraison"]

# id, name, category, resource, duration (working days), deps (list of ids)
TASKS = [
    # ── Cadrage ────────────────────────────────────────────────────────────────
    {"id":  1, "name": "Kick-off & Définition du MVP BookOne",        "category": "Cadrage",   "resource": "Chef de Projet",    "duration": 2, "deps": []},
    {"id":  2, "name": "Spécifications fonctionnelles",                "category": "Cadrage",   "resource": "Chef de Projet",    "duration": 4, "deps": [1]},
    {"id":  3, "name": "Architecture technique (mobile + API)",        "category": "Cadrage",   "resource": "Freelance Backend", "duration": 5, "deps": [1]},
    # ── Design / Maquettage ───────────────────────────────────────────────────
    {"id":  4, "name": "Maquettes – Onboarding & Connexion",          "category": "Design",    "resource": "Stagiaire QA/UX",  "duration": 4, "deps": [2]},
    {"id":  5, "name": "Maquettes – Catalogue & Géolocalisation",     "category": "Design",    "resource": "Stagiaire QA/UX",  "duration": 4, "deps": [4]},
    {"id":  6, "name": "Maquettes – Scan & Dépôt de livres",         "category": "Design",    "resource": "Stagiaire QA/UX",  "duration": 3, "deps": [4]},
    {"id":  7, "name": "Maquettes – Achat & Messagerie",              "category": "Design",    "resource": "Stagiaire QA/UX",  "duration": 3, "deps": [4]},
    # ── Backend ───────────────────────────────────────────────────────────────
    {"id":  8, "name": "Setup infra cloud & CI/CD",                   "category": "Backend",   "resource": "Freelance Backend", "duration": 3, "deps": [3]},
    {"id":  9, "name": "API Auth & Gestion des comptes",              "category": "Backend",   "resource": "Freelance Backend", "duration": 5, "deps": [8]},
    {"id": 10, "name": "API Catalogue & Géolocalisation",             "category": "Backend",   "resource": "Freelance Backend", "duration": 7, "deps": [8]},
    {"id": 11, "name": "API Scan & Dépôt de livres",                 "category": "Backend",   "resource": "Freelance Backend", "duration": 4, "deps": [9]},
    {"id": 12, "name": "API Paiement 1€ (Stripe)",                   "category": "Backend",   "resource": "Freelance Backend", "duration": 6, "deps": [9, 11]},
    {"id": 13, "name": "API Messagerie & Notifications Push",         "category": "Backend",   "resource": "Freelance Backend", "duration": 5, "deps": [9]},
    {"id": 14, "name": "API Wishlist (souhaits de livres)",           "category": "Backend",   "resource": "Freelance Backend", "duration": 3, "deps": [10]},
    # ── Mobile ────────────────────────────────────────────────────────────────
    {"id": 15, "name": "Écran Onboarding & Connexion",               "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 4, "deps": [4, 9]},
    {"id": 16, "name": "Écran Catalogue & Carte (géoloc.)",          "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 6, "deps": [5, 10, 15]},
    {"id": 17, "name": "Mode Invité (consultation sans compte)",      "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 2, "deps": [16]},
    {"id": 18, "name": "Écran Scan & Dépôt de livres",              "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 5, "deps": [6, 11, 15]},
    {"id": 19, "name": "Écran Favoris",                               "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 2, "deps": [16]},
    {"id": 20, "name": "Écran Achat & Paiement à 1€",               "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 5, "deps": [7, 12, 15]},
    {"id": 21, "name": "Écran Messagerie & RDV livraison",           "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 4, "deps": [13, 15]},
    {"id": 22, "name": "Notifications Push (vente & souhait)",       "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 3, "deps": [13, 15]},
    {"id": 23, "name": "Confirmation remise en main propre",         "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 2, "deps": [20, 21]},
    {"id": 24, "name": "Écran Wishlist (souhaits de livres)",        "category": "Mobile",    "resource": "Alternant Mobile",  "duration": 2, "deps": [14, 15]},
    # ── QA ────────────────────────────────────────────────────────────────────
    {"id": 25, "name": "Tests unitaires Backend",                     "category": "QA",        "resource": "Stagiaire QA/UX",  "duration": 4, "deps": [9, 10, 11, 12, 13, 14]},
    {"id": 26, "name": "Tests intégration Mobile",                    "category": "QA",        "resource": "Stagiaire QA/UX",  "duration": 4, "deps": [16, 17, 18, 19, 20, 21, 22, 23, 24]},
    {"id": 27, "name": "Tests E2E & Performance",                     "category": "QA",        "resource": "Stagiaire QA/UX",  "duration": 4, "deps": [25, 26]},
    {"id": 28, "name": "Beta test utilisateurs (50 early adopters)",  "category": "QA",        "resource": "Stagiaire QA/UX",  "duration": 5, "deps": [27]},
    # ── Livraison ─────────────────────────────────────────────────────────────
    {"id": 29, "name": "Soumission App Store & Play Store",          "category": "Livraison", "resource": "Chef de Projet",    "duration": 3, "deps": [28]},
    {"id": 30, "name": "Go-live & Monitoring production",            "category": "Livraison", "resource": "Chef de Projet",    "duration": 2, "deps": [29]},
]
