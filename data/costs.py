"""
Données de coûts détaillés : licences, infrastructure, RH par phase, formation.
"""

# ── Ressources : TJM + jours alloués par phase ────────────────────────────────
# jours_ph1/ph2/ph3 = jours ouvrés facturés sur chaque phase
RESOURCES_DETAIL = {
    "Chef de Projet": {
        "tjm":       600,
        "type":      "CDI",
        "color":     "#4a6fa5",
        "jours":     {"Phase 1": 6, "Phase 2": 10, "Phase 3": 8},
        "note":      "Pilotage global, reporting, coordination client",
    },
    "Freelance Backend": {
        "tjm":       750,
        "type":      "Freelance",
        "color":     "#9b2335",
        "jours":     {"Phase 1": 5, "Phase 2": 35, "Phase 3": 6},
        "note":      "APIs Node.js, Stripe, Google Maps, CI/CD",
    },
    "Alternant Mobile": {
        "tjm":       200,
        "type":      "Alternant",
        "color":     "#3d7a5c",
        "jours":     {"Phase 1": 3, "Phase 2": 38, "Phase 3": 6},
        "note":      "React Native, écrans, intégration API, tests",
    },
    "Stagiaire QA/UX": {
        "tjm":       150,
        "type":      "Stagiaire",
        "color":     "#c89b3c",
        "jours":     {"Phase 1": 14, "Phase 2": 10, "Phase 3": 17},
        "note":      "Maquettes Figma, tests QA, beta test, documentation",
    },
}

# ── Licences logicielles ───────────────────────────────────────────────────────
# prix_mois = tarif mensuel HT
# duree_mois = nb de mois utilisés sur le projet
# utilisateurs = nb de sièges/licences
LICENSES = [
    {
        "outil":       "Figma",
        "categorie":   "Design",
        "plan":        "Professional",
        "prix_mois":   45.0,
        "utilisateurs":2,
        "duree_mois":  3,
        "note":        "2 éditeurs (stagiaire + CDP) · 3 mois de maquettage",
    },
    {
        "outil":       "GitHub",
        "categorie":   "Dev",
        "plan":        "Team",
        "prix_mois":   8.0,
        "utilisateurs":4,
        "duree_mois":  6,
        "note":        "4 contributeurs, Actions CI/CD incluses",
    },
    {
        "outil":       "Jira",
        "categorie":   "Gestion de projet",
        "plan":        "Standard",
        "prix_mois":   8.15,
        "utilisateurs":4,
        "duree_mois":  6,
        "note":        "Suivi des sprints et backlogs",
    },
    {
        "outil":       "Confluence",
        "categorie":   "Gestion de projet",
        "plan":        "Standard",
        "prix_mois":   5.75,
        "utilisateurs":4,
        "duree_mois":  6,
        "note":        "Documentation technique et fonctionnelle",
    },
    {
        "outil":       "Slack",
        "categorie":   "Communication",
        "plan":        "Pro",
        "prix_mois":   7.25,
        "utilisateurs":4,
        "duree_mois":  6,
        "note":        "Communication équipe, intégrations GitHub/Jira",
    },
    {
        "outil":       "Stripe",
        "categorie":   "Paiement",
        "plan":        "Pay-per-use",
        "prix_mois":   0.0,
        "utilisateurs":1,
        "duree_mois":  6,
        "note":        "1,4 % + 0,25 € / transaction · intégré dans coûts variables",
    },
    {
        "outil":       "Sentry",
        "categorie":   "Monitoring",
        "plan":        "Team",
        "prix_mois":   26.0,
        "utilisateurs":1,
        "duree_mois":  3,
        "note":        "Monitoring erreurs production à partir de la Phase 3",
    },
    {
        "outil":       "TestFlight / Firebase",
        "categorie":   "QA",
        "plan":        "Gratuit",
        "prix_mois":   0.0,
        "utilisateurs":1,
        "duree_mois":  2,
        "note":        "Distribution beta iOS (TestFlight) et Android (Firebase App Distrib.)",
    },
    {
        "outil":       "Apple Developer",
        "categorie":   "Déploiement",
        "plan":        "Annual",
        "prix_mois":   8.25,
        "utilisateurs":1,
        "duree_mois":  12,
        "note":        "Compte développeur Apple — 99 $/an",
    },
    {
        "outil":       "Google Play Console",
        "categorie":   "Déploiement",
        "plan":        "One-time",
        "prix_mois":   2.08,
        "utilisateurs":1,
        "duree_mois":  12,
        "note":        "Frais d'inscription unique 25 $ (lissé sur 12 mois)",
    },
    {
        "outil":       "Notion",
        "categorie":   "Gestion de projet",
        "plan":        "Plus",
        "prix_mois":   10.0,
        "utilisateurs":4,
        "duree_mois":  6,
        "note":        "Wiki interne, roadmap publique",
    },
    {
        "outil":       "Postman",
        "categorie":   "Dev",
        "plan":        "Basic",
        "prix_mois":   14.0,
        "utilisateurs":2,
        "duree_mois":  4,
        "note":        "Tests et documentation des APIs",
    },
]

# ── Infrastructure cloud & APIs ────────────────────────────────────────────────
# cout_mois = coût mensuel moyen HT estimé
# phase = phases concernées
INFRASTRUCTURE = [
    {
        "service":    "Railway (backend API)",
        "fournisseur":"Railway.app",
        "categorie":  "Hébergement",
        "cout_mois":  29.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Serveur Node.js — plan Pro, scalable",
    },
    {
        "service":    "PlanetScale (base de données)",
        "fournisseur":"PlanetScale",
        "categorie":  "Base de données",
        "cout_mois":  39.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "MySQL serverless, branching intégré",
    },
    {
        "service":    "Redis Cloud (cache & sessions)",
        "fournisseur":"Redis Inc.",
        "categorie":  "Cache",
        "cout_mois":  15.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Cache API catalogue, sessions JWT",
    },
    {
        "service":    "Cloudflare R2 (stockage images)",
        "fournisseur":"Cloudflare",
        "categorie":  "Stockage",
        "cout_mois":  12.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Photos couvertures livres, avatars utilisateurs",
    },
    {
        "service":    "Google Maps Platform",
        "fournisseur":"Google",
        "categorie":  "API externe",
        "cout_mois":  180.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Geocoding + Maps SDK · quota estimé 10 k req/mois · RISQUE dépassement",
    },
    {
        "service":    "Firebase Cloud Messaging",
        "fournisseur":"Google",
        "categorie":  "Notifications",
        "cout_mois":  0.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Push notifications iOS & Android — gratuit jusqu'à 1 M msgs/mois",
    },
    {
        "service":    "Open Library API",
        "fournisseur":"Internet Archive",
        "categorie":  "API externe",
        "cout_mois":  0.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Métadonnées livres par ISBN — API publique, gratuite",
    },
    {
        "service":    "Twilio (SMS 2FA)",
        "fournisseur":"Twilio",
        "categorie":  "API externe",
        "cout_mois":  28.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Vérification téléphone à l'inscription (~500 SMS/mois estimé)",
    },
    {
        "service":    "Resend (emails transactionnels)",
        "fournisseur":"Resend",
        "categorie":  "Email",
        "cout_mois":  20.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Confirmations, reçus paiement, alertes wishlist",
    },
    {
        "service":    "Datadog (APM & logs)",
        "fournisseur":"Datadog",
        "categorie":  "Monitoring",
        "cout_mois":  55.0,
        "phases":     ["Phase 3"],
        "note":       "Observabilité production, alertes latence",
    },
    {
        "service":    "Nom de domaine bookone.fr",
        "fournisseur":"OVHcloud",
        "categorie":  "DNS",
        "cout_mois":  1.2,
        "phases":     ["Phase 1", "Phase 2", "Phase 3"],
        "note":       "Domaine + certificat SSL — 14,40 €/an",
    },
    {
        "service":    "Expo EAS (build mobile)",
        "fournisseur":"Expo",
        "categorie":  "Build",
        "cout_mois":  29.0,
        "phases":     ["Phase 2", "Phase 3"],
        "note":       "Builds React Native iOS & Android en cloud",
    },
]

# ── Formation & divers ─────────────────────────────────────────────────────────
FORMATION = [
    {
        "intitule":  "Formation React Native avancé",
        "destinataire": "Alternant Mobile",
        "cout":      480.0,
        "phase":     "Phase 1",
        "note":      "Udemy Business — animations, performance, bridging natif",
    },
    {
        "intitule":  "Certification Stripe (PCI-DSS)",
        "destinataire": "Freelance Backend",
        "cout":      350.0,
        "phase":     "Phase 2",
        "note":      "Conformité paiement, rapport SAQ A requis",
    },
    {
        "intitule":  "Atelier tests E2E (Detox/Maestro)",
        "destinataire": "Stagiaire QA/UX",
        "cout":      290.0,
        "phase":     "Phase 2",
        "note":      "Tests automatisés sur simulateurs iOS & Android",
    },
    {
        "intitule":  "Formation App Store Connect",
        "destinataire": "Chef de Projet",
        "cout":      120.0,
        "phase":     "Phase 3",
        "note":      "Processus de soumission, metadata, screenshots",
    },
    {
        "intitule":  "Accès Nielsen BookData",
        "destinataire": "Chef de Projet",
        "cout":      600.0,
        "phase":     "Phase 1",
        "note":      "Base de données ISBN / métadonnées livres — benchmark marché",
    },
]

# ── Coûts non planifiés (imprévus) ────────────────────────────────────────────
UNPLANNED = [
    {
        "libelle":  "3 itérations maquettes UX CEO",
        "phase":    "Phase 1",
        "cout":     450.0,
        "cause":    "Refus CEO · 3 cycles de révision supplémentaires",
    },
    {
        "libelle":  "Dépassement quota Google Maps API",
        "phase":    "Phase 2",
        "cout":     380.0,
        "cause":    "Tests en conditions réelles > quota prévu",
    },
    {
        "libelle":  "Congés imprévisibles freelance (10 j)",
        "phase":    "Phase 2",
        "cout":     7_500.0,
        "cause":    "10 jours freelance à 750 €/j non anticipés",
    },
    {
        "libelle":  "Audit sécurité PCI-DSS externe",
        "phase":    "Phase 2",
        "cout":     1_200.0,
        "cause":    "Exigence Stripe pour conformité paiement",
    },
    {
        "libelle":  "Retard App Store (resoumission)",
        "phase":    "Phase 3",
        "cout":     900.0,
        "cause":    "2 jours CDP + frais tests supplémentaires",
    },
    {
        "libelle":  "Bug critique paiement en beta",
        "phase":    "Phase 3",
        "cout":     1_200.0,
        "cause":    "3 jours freelance backend en urgence",
    },
]
