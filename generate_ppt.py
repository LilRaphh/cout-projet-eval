"""
Génère BookOne_Dashboard.pptx — présentation storytelling 10 slides.
Exécuter :  python generate_ppt.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import pptx.oxml.ns as nsmap
from lxml import etree
from collections import Counter
from datetime import date

from data.tasks import TASKS, TASK_CATEGORIES, RESOURCES
from data.phases import PHASES, PHASE_COLORS

# ── Palette ───────────────────────────────────────────────────────────────────
DARK_BG   = RGBColor(0x13, 0x0f, 0x08)
CARD_BG   = RGBColor(0x1c, 0x17, 0x10)
ELEVATED  = RGBColor(0x26, 0x20, 0x0f)
OR        = RGBColor(0xc8, 0x9b, 0x3c)
BORDEAUX  = RGBColor(0x9b, 0x23, 0x35)
FORET     = RGBColor(0x3d, 0x7a, 0x5c)
ENCRE     = RGBColor(0x4a, 0x6f, 0xa5)
ROUGE     = RGBColor(0xc0, 0x39, 0x2b)
VIOLET    = RGBColor(0x7d, 0x5a, 0x8a)
TEXT_PRI  = RGBColor(0xf2, 0xe8, 0xd5)
TEXT_MUT  = RGBColor(0x9c, 0x8b, 0x6e)
TEXT_DIM  = RGBColor(0x5c, 0x4e, 0x36)
WHITE     = RGBColor(0xff, 0xff, 0xff)

# Slide size 16:9 widescreen
W = Inches(13.33)
H = Inches(7.5)

# ── Helpers ────────────────────────────────────────────────────────────────────
def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width  = W
    prs.slide_height = H
    return prs

def blank_slide(prs: Presentation):
    blank_layout = prs.slide_layouts[6]  # totally blank
    return prs.slides.add_slide(blank_layout)

def fill_bg(slide, color: RGBColor):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, fill_color: RGBColor, alpha=None):
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        left, top, width, height,
    )
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    return shape

def add_text(slide, text, left, top, width, height,
             font_size=14, bold=False, italic=False,
             color: RGBColor = TEXT_PRI, align=PP_ALIGN.LEFT,
             font_name="Georgia"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = font_name
    return txBox

def add_label_value(slide, label, value,
                    left, top, width,
                    label_size=9, value_size=22,
                    label_color=TEXT_MUT, value_color=TEXT_PRI,
                    accent_color=OR):
    # accent bar
    add_rect(slide, left, top, Inches(0.04), Inches(0.55), accent_color)
    # label
    add_text(slide, label.upper(), left + Inches(0.12), top, width, Inches(0.22),
             font_size=label_size, color=label_color, italic=False)
    # value
    add_text(slide, value, left + Inches(0.12), top + Inches(0.2), width, Inches(0.45),
             font_size=value_size, bold=True, color=value_color, font_name="Georgia")

def add_chapter(slide, text, left=Inches(0.55), top=Inches(0.28)):
    add_text(slide, text.upper(), left, top, Inches(8), Inches(0.25),
             font_size=7.5, color=OR, italic=False, font_name="Georgia")

def add_divider(slide, left, top, width=Inches(1.2), color=OR):
    add_rect(slide, left, top, width, Inches(0.015), color)

def add_slide_num(slide, n, total=10):
    add_text(slide, f"{n:02d} / {total:02d}",
             W - Inches(1.5), H - Inches(0.38), Inches(1.3), Inches(0.3),
             font_size=8, color=TEXT_DIM, align=PP_ALIGN.RIGHT)

def fmt_eur(v):
    if v >= 1_000:
        return f"{v/1_000:.0f} k€"
    return f"{v} €"

# ── Pre-computed stats ─────────────────────────────────────────────────────────
TOTAL_BUDGET = sum(p["budget_total"] for p in PHASES.values())
TOTAL_REAL   = sum(p["real_cost"]    for p in PHASES.values())
TOTAL_TASKS  = len(TASKS)
DONE_TASKS   = sum(1 for t in TASKS if t.get("done", True))
N_RESOURCES  = len(RESOURCES)

all_risks = []
for p in PHASES.values():
    all_risks.extend(p["risks"])
n_high = sum(1 for _, l in all_risks if l == "high")
n_med  = sum(1 for _, l in all_risks if l == "med")
n_low  = sum(1 for _, l in all_risks if l == "low")

cat_counts  = Counter(t["category"] for t in TASKS)
cats        = list(TASK_CATEGORIES.keys())
counts_list = [cat_counts.get(c, 0) for c in cats]

SAVINGS = TOTAL_BUDGET - TOTAL_REAL

# ── Slides ─────────────────────────────────────────────────────────────────────

def slide_cover(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    # left accent strip
    add_rect(sl, 0, 0, Inches(0.08), H, OR)
    # decorative large rect right
    add_rect(sl, W - Inches(4.5), 0, Inches(4.5), H, CARD_BG)
    add_rect(sl, W - Inches(4.5), 0, Inches(0.015), H, OR)

    # ornament top
    add_text(sl, "✦ ─────────── ✦", Inches(0.55), Inches(0.5), Inches(6), Inches(0.3),
             font_size=7, color=TEXT_DIM, font_name="Georgia")

    add_text(sl, "PROJET", Inches(0.55), Inches(1.1), Inches(6), Inches(0.35),
             font_size=9, color=OR, italic=False, font_name="Georgia")

    add_text(sl, "BookOne", Inches(0.55), Inches(1.45), Inches(7), Inches(1.4),
             font_size=72, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")

    add_text(sl, "Dashboard opérationnel · Sup de Vinci · 2025",
             Inches(0.55), Inches(2.85), Inches(7), Inches(0.35),
             font_size=10, color=TEXT_MUT, italic=True, font_name="Georgia")

    add_divider(sl, Inches(0.55), Inches(3.3), Inches(2))

    summary = (
        f"3 phases  ·  {TOTAL_TASKS} tâches  ·  {N_RESOURCES} ressources\n"
        f"Budget total : {fmt_eur(TOTAL_BUDGET)}  ·  Réel : {fmt_eur(TOTAL_REAL)}"
    )
    add_text(sl, summary, Inches(0.55), Inches(3.55), Inches(7), Inches(0.7),
             font_size=11, color=TEXT_MUT, font_name="Georgia")

    # right panel — concept pills
    for i, (label, color) in enumerate([
        ("📚  Scanner 3 livres à donner", OR),
        ("💶  Acheter n'importe quel livre pour 1 €", FORET),
        ("📍  Catalogue géolocalisé", ENCRE),
        ("💳  Paiement Stripe sécurisé", BORDEAUX),
    ]):
        top = Inches(1.8) + i * Inches(0.95)
        add_rect(sl, W - Inches(4.2), top, Inches(3.7), Inches(0.72), ELEVATED)
        add_text(sl, label, W - Inches(4.0), top + Inches(0.18), Inches(3.5), Inches(0.45),
                 font_size=11, color=TEXT_PRI, font_name="Georgia")

    # bottom ornament
    add_text(sl, "✦ ─────────── ✦", Inches(0.55), H - Inches(0.55), Inches(6), Inches(0.3),
             font_size=7, color=TEXT_DIM, font_name="Georgia")
    add_slide_num(sl, 1)


def slide_concept(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, BORDEAUX)

    add_chapter(sl, "Prologue · Le concept")
    add_text(sl, "Le principe BookOne", Inches(0.55), Inches(0.65), Inches(12), Inches(0.8),
             font_size=38, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(1.55), color=BORDEAUX)

    add_text(sl,
        "Chaque utilisateur scanne 3 livres à offrir — en échange,\n"
        "il peut acheter n'importe quel livre du catalogue pour 1 €.\n"
        "L'économie du don transformée en marketplace.",
        Inches(0.55), Inches(1.75), Inches(7.5), Inches(1.2),
        font_size=14, color=TEXT_MUT, italic=True, font_name="Georgia")

    # 4 feature cards
    features = [
        ("📷", "Scan ISBN", "Reconnaissance instantanée\nvia caméra"),
        ("🗺️",  "Géoloc",   "Catalogue & remise\nen main propre"),
        ("💳", "Paiement",  "Stripe · 1 € · PCI-DSS"),
        ("🔔", "Notifs",    "Push + messagerie\nin-app"),
    ]
    card_w = Inches(2.8)
    gap    = Inches(0.3)
    start  = Inches(0.55)
    for i, (icon, title, desc) in enumerate(features):
        lft = start + i * (card_w + gap)
        add_rect(sl, lft, Inches(3.2), card_w, Inches(2.8), CARD_BG)
        add_rect(sl, lft, Inches(3.2), card_w, Inches(0.015), BORDEAUX)
        add_text(sl, icon,  lft + Inches(0.2), Inches(3.35), card_w, Inches(0.6), font_size=26, color=WHITE)
        add_text(sl, title, lft + Inches(0.2), Inches(3.95), card_w, Inches(0.4),
                 font_size=13, bold=True, color=TEXT_PRI, font_name="Georgia")
        add_text(sl, desc,  lft + Inches(0.2), Inches(4.4),  card_w, Inches(0.8),
                 font_size=10, color=TEXT_MUT, italic=True, font_name="Georgia")

    add_slide_num(sl, 2)


def slide_equipe(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, ENCRE)

    add_chapter(sl, "Chapitre I · L'équipe")
    add_text(sl, "4 profils, une vision", Inches(0.55), Inches(0.65), Inches(12), Inches(0.8),
             font_size=38, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(1.55), color=ENCRE)

    members = [
        ("Chef de Projet",    "CDI",       "600 €/j", ENCRE),
        ("Freelance Backend", "Freelance", "750 €/j", BORDEAUX),
        ("Alternant Mobile",  "Alternant", "200 €/j", FORET),
        ("Stagiaire QA/UX",  "Stagiaire", "150 €/j", OR),
    ]
    card_w = Inches(2.8)
    gap    = Inches(0.3)
    for i, (name, status, rate, color) in enumerate(members):
        lft = Inches(0.55) + i * (card_w + gap)
        add_rect(sl, lft, Inches(2.0), card_w, Inches(2.2), CARD_BG)
        add_rect(sl, lft, Inches(2.0), card_w, Inches(0.06), color)
        add_text(sl, name,   lft + Inches(0.18), Inches(2.2),  card_w, Inches(0.45),
                 font_size=13, bold=True, color=TEXT_PRI, font_name="Georgia")
        add_text(sl, status, lft + Inches(0.18), Inches(2.65), card_w, Inches(0.3),
                 font_size=9,  color=color, font_name="Georgia")
        add_text(sl, rate,   lft + Inches(0.18), Inches(3.0),  card_w, Inches(0.3),
                 font_size=11, bold=True, color=TEXT_MUT, font_name="Georgia")

    # KPIs
    total_rh = sum(
        sum(r["budget"] for r in p["resources"].values())
        for p in PHASES.values()
    )
    total_jh = sum(t.get("duration", 5) for t in TASKS)
    fl_cost  = sum(
        sum(r["budget"] for rn, r in p["resources"].items() if rn == "Freelance Backend")
        for p in PHASES.values()
    )
    pct_fl = round(fl_cost / total_rh * 100) if total_rh else 0

    for i, (label, val, color) in enumerate([
        ("Budget RH estimé", fmt_eur(total_rh), OR),
        ("Jours / homme",    f"{total_jh} j",  ENCRE),
        ("Part freelance",   f"{pct_fl} %",    BORDEAUX),
    ]):
        lft = Inches(0.55) + i * Inches(4.35)
        add_label_value(sl, label, val, lft, Inches(4.7), Inches(4), accent_color=color)

    add_slide_num(sl, 3)


def slide_planning(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, FORET)

    add_chapter(sl, "Chapitre II · Le planning")
    add_text(sl, "6 mois, 30 tâches", Inches(0.55), Inches(0.65), Inches(12), Inches(0.8),
             font_size=38, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(1.55), color=FORET)

    # Phase timeline bars
    phase_info = [
        ("Phase 1 – Cadrage & Maquettage",       "Jan → Fév 2025", 0.18, OR),
        ("Phase 2 – Développement",              "Fév → Mai 2025", 0.66, BORDEAUX),
        ("Phase 3 – Tests & Mise en Production", "Mai → Juin 2025",0.16, FORET),
    ]
    total_bar_w = Inches(9.0)
    bar_left = Inches(3.6)
    bar_top  = Inches(2.0)
    for i, (name, dates, ratio, color) in enumerate(phase_info):
        top = bar_top + i * Inches(0.9)
        add_text(sl, name, Inches(0.55), top + Inches(0.08), Inches(2.9), Inches(0.4),
                 font_size=9.5, color=TEXT_MUT, italic=True, font_name="Georgia")
        add_text(sl, dates, Inches(0.55), top + Inches(0.38), Inches(2.9), Inches(0.3),
                 font_size=8, color=TEXT_DIM, font_name="Georgia")
        # track
        add_rect(sl, bar_left, top + Inches(0.1), total_bar_w, Inches(0.32), ELEVATED)
        # fill
        add_rect(sl, bar_left, top + Inches(0.1), int(total_bar_w * ratio), Inches(0.32), color)

    # Tasks by category
    cat_colors_rgb = {
        "Cadrage":  OR,
        "Design":   VIOLET,
        "Backend":  BORDEAUX,
        "Mobile":   ENCRE,
        "QA":       FORET,
        "Livraison":TEXT_DIM,
    }
    col_w = Inches(1.9)
    for i, c in enumerate(cats):
        lft = Inches(0.55) + i * (col_w + Inches(0.15))
        cnt = cat_counts.get(c, 0)
        color = cat_colors_rgb.get(c, TEXT_MUT)
        add_rect(sl, lft, Inches(4.2), col_w, Inches(0.015), color)
        add_text(sl, c,   lft, Inches(4.35), col_w, Inches(0.3),
                 font_size=8, color=color, font_name="Georgia")
        add_text(sl, str(cnt), lft, Inches(4.65), col_w, Inches(0.5),
                 font_size=22, bold=True, color=TEXT_PRI, font_name="Georgia")
        add_text(sl, "tâches", lft, Inches(5.1), col_w, Inches(0.3),
                 font_size=8, color=TEXT_DIM, font_name="Georgia")

    add_slide_num(sl, 4)


def slide_phase(prs, phase_key, slide_n, chapter):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    p = PHASES[phase_key]
    color_hex = PHASE_COLORS[phase_key]
    r, g, b = int(color_hex[1:3],16), int(color_hex[3:5],16), int(color_hex[5:7],16)
    color = RGBColor(r, g, b)
    add_rect(sl, 0, 0, Inches(0.08), H, color)

    add_chapter(sl, chapter)
    short_name = phase_key.split("–")[1].strip() if "–" in phase_key else phase_key
    add_text(sl, short_name, Inches(0.55), Inches(0.65), Inches(12), Inches(0.8),
             font_size=34, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(1.55), color=color)

    # KPIs row
    budget   = p["budget_total"]
    real     = p["real_cost"]
    done     = p["tasks_done"]
    planned  = p["tasks_planned"]
    savings  = budget - real
    pct      = round(done / planned * 100) if planned else 0
    date_s, date_e = p["date_range"]

    kpis = [
        ("Budget prévu",   fmt_eur(budget),   OR),
        ("Coût réel",      fmt_eur(real),     BORDEAUX if real > budget else FORET),
        ("Écart",          f"{'−' if savings < 0 else '+'}{fmt_eur(abs(savings))}", FORET if savings >= 0 else ROUGE),
        ("Avancement",     f"{pct} %",        color),
        ("Période",        f"{date_s[:7]}", TEXT_MUT),
    ]
    kpi_w = Inches(2.4)
    for i, (label, val, c) in enumerate(kpis):
        lft = Inches(0.55) + i * (kpi_w + Inches(0.1))
        add_label_value(sl, label, val, lft, Inches(1.8), kpi_w, accent_color=c, value_color=c)

    # Risks
    risks = p["risks"]
    add_text(sl, "Risques identifiés", Inches(0.55), Inches(3.0), Inches(12), Inches(0.3),
             font_size=9, color=TEXT_MUT, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(3.3), Inches(3), color)

    risk_colors = {"high": ROUGE, "med": OR, "low": FORET}
    risk_labels = {"high": "CRITIQUE", "med": "MODERE", "low": "FAIBLE"}
    for i, (rname, rlevel) in enumerate(risks[:4]):
        top = Inches(3.5) + i * Inches(0.72)
        rc = risk_colors[rlevel]
        add_rect(sl, Inches(0.55), top + Inches(0.08), Inches(0.06), Inches(0.38), rc)
        add_text(sl, risk_labels[rlevel], Inches(0.7), top, Inches(1.2), Inches(0.3),
                 font_size=7, bold=True, color=rc, font_name="Georgia")
        add_text(sl, rname, Inches(0.7), top + Inches(0.25), Inches(9), Inches(0.35),
                 font_size=10, color=TEXT_PRI, font_name="Georgia")

    # Resources
    add_text(sl, "Ressources", Inches(9.8), Inches(3.0), Inches(3), Inches(0.3),
             font_size=9, color=TEXT_MUT, font_name="Georgia")
    add_divider(sl, Inches(9.8), Inches(3.3), Inches(3), color)
    for i, (rname, rdata) in enumerate(p["resources"].items()):
        top = Inches(3.5) + i * Inches(0.72)
        add_text(sl, rname, Inches(9.8), top, Inches(3.3), Inches(0.3),
                 font_size=9, color=TEXT_MUT, italic=True, font_name="Georgia")
        pct_r = round(rdata["consumed"] / rdata["budget"] * 100) if rdata["budget"] else 0
        add_text(sl, f"{fmt_eur(rdata['consumed'])} / {fmt_eur(rdata['budget'])}  ({pct_r} %)",
                 Inches(9.8), top + Inches(0.28), Inches(3.3), Inches(0.35),
                 font_size=10, bold=True, color=TEXT_PRI, font_name="Georgia")

    add_slide_num(sl, slide_n)


def slide_budget(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, OR)

    add_chapter(sl, "Chapitre VII · Budget consolidé")
    add_text(sl, "Vision financière\nglobale", Inches(0.55), Inches(0.65), Inches(6), Inches(1.6),
             font_size=38, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(2.35), color=OR)

    # Summary KPIs
    for i, (label, val, color) in enumerate([
        ("Budget total",   fmt_eur(TOTAL_BUDGET), OR),
        ("Coût réel",      fmt_eur(TOTAL_REAL),   BORDEAUX),
        ("Économies",      f"+{fmt_eur(SAVINGS)}", FORET),
        ("Taux consommé",  f"{round(TOTAL_REAL/TOTAL_BUDGET*100)} %", ENCRE),
    ]):
        lft = Inches(0.55) + i * Inches(3.18)
        add_label_value(sl, label, val, lft, Inches(2.65), Inches(3), accent_color=color, value_color=color)

    # Phase budget bars (waterfall style)
    phases_data = [
        ("Phase 1", PHASES["Phase 1 – Cadrage & Maquettage"],   OR),
        ("Phase 2", PHASES["Phase 2 – Développement"],          BORDEAUX),
        ("Phase 3", PHASES["Phase 3 – Tests & Mise en Production"], FORET),
    ]
    max_b = max(p["budget_total"] for _, p, _ in phases_data)
    bar_area_w = Inches(11.5)
    bar_h      = Inches(0.5)
    for i, (name, ph, color) in enumerate(phases_data):
        top = Inches(4.0) + i * Inches(0.95)
        # label
        add_text(sl, name, Inches(0.55), top + Inches(0.05), Inches(1.3), Inches(0.4),
                 font_size=9, color=TEXT_MUT, font_name="Georgia")
        # budget track
        add_rect(sl, Inches(1.9), top, int(bar_area_w * (ph["budget_total"] / max_b)), bar_h, ELEVATED)
        # real fill
        add_rect(sl, Inches(1.9), top, int(bar_area_w * (ph["real_cost"] / max_b)), bar_h, color)
        # amounts
        add_text(sl, f"{fmt_eur(ph['real_cost'])} / {fmt_eur(ph['budget_total'])}",
                 Inches(1.9) + int(bar_area_w * (ph["budget_total"] / max_b)) + Inches(0.1),
                 top + Inches(0.05), Inches(2.5), Inches(0.4),
                 font_size=9, color=TEXT_MUT, font_name="Georgia")

    add_slide_num(sl, 8)


def slide_risques(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, ROUGE)

    add_chapter(sl, "Chapitre VIII · Risques & alertes")
    add_text(sl, "Cartographie\ndes risques", Inches(0.55), Inches(0.65), Inches(6), Inches(1.6),
             font_size=38, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(2.35), color=ROUGE)

    # KPIs
    for i, (label, val, color) in enumerate([
        ("Critiques", str(n_high), ROUGE),
        ("Modérés",   str(n_med),  OR),
        ("Faibles",   str(n_low),  FORET),
        ("Total",     str(len(all_risks)), TEXT_MUT),
    ]):
        lft = Inches(0.55) + i * Inches(3.18)
        add_label_value(sl, label, val, lft, Inches(2.65), Inches(3), accent_color=color, value_color=color)

    # Risk list
    rc_map = {"high": ROUGE, "med": OR, "low": FORET}
    rl_map = {"high": "CRITIQUE", "med": "MODERE", "low": "FAIBLE"}
    for i, (rname, rlevel) in enumerate(all_risks[:7]):
        top = Inches(3.8) + i * Inches(0.5)
        rc = rc_map[rlevel]
        add_rect(sl, Inches(0.55), top + Inches(0.06), Inches(0.05), Inches(0.32), rc)
        add_text(sl, rl_map[rlevel], Inches(0.7), top, Inches(1.1), Inches(0.28),
                 font_size=7, bold=True, color=rc, font_name="Georgia")
        add_text(sl, rname[:70], Inches(0.7), top + Inches(0.22), Inches(11.5), Inches(0.3),
                 font_size=9.5, color=TEXT_PRI, font_name="Georgia")

    add_slide_num(sl, 9)


def slide_bilan(prs):
    sl = blank_slide(prs)
    fill_bg(sl, DARK_BG)
    add_rect(sl, 0, 0, Inches(0.08), H, VIOLET)

    # Right panel
    add_rect(sl, W - Inches(5), 0, Inches(5), H, CARD_BG)
    add_rect(sl, W - Inches(5), 0, Inches(0.015), H, VIOLET)

    add_chapter(sl, "Épilogue · Bilan & perspectives")
    add_text(sl, "BookOne,\nprêt à décoller.", Inches(0.55), Inches(0.8), Inches(7.5), Inches(2.0),
             font_size=46, bold=True, italic=True, color=TEXT_PRI, font_name="Georgia")
    add_divider(sl, Inches(0.55), Inches(2.9), Inches(2), color=VIOLET)

    bullets = [
        f"Budget respecté : {fmt_eur(TOTAL_REAL)} / {fmt_eur(TOTAL_BUDGET)} ({round(TOTAL_REAL/TOTAL_BUDGET*100)} %)",
        f"{DONE_TASKS} / {TOTAL_TASKS} tâches livrées",
        f"{n_high} risque(s) critique(s) — plan d'action actif",
        "App Store & Google Play : soumission planifiée Juin 2025",
        "Prochaine étape : campagne de lancement & scale",
    ]
    for i, b in enumerate(bullets):
        top = Inches(3.1) + i * Inches(0.62)
        add_rect(sl, Inches(0.55), top + Inches(0.12), Inches(0.06), Inches(0.28), VIOLET)
        add_text(sl, b, Inches(0.75), top, Inches(7.5), Inches(0.5),
                 font_size=11, color=TEXT_MUT, font_name="Georgia")

    # Right panel stats
    add_text(sl, "En chiffres", W - Inches(4.7), Inches(0.6), Inches(4.4), Inches(0.4),
             font_size=10, color=OR, font_name="Georgia")
    stats = [
        ("Budget total",     fmt_eur(TOTAL_BUDGET)),
        ("Coût réel",        fmt_eur(TOTAL_REAL)),
        ("Économies",        f"+{fmt_eur(SAVINGS)}"),
        ("Tâches livrées",   f"{DONE_TASKS}/{TOTAL_TASKS}"),
        ("Risques critiques",str(n_high)),
        ("Durée projet",     "6 mois"),
        ("Équipe",           f"{N_RESOURCES} personnes"),
    ]
    for i, (label, val) in enumerate(stats):
        top = Inches(1.15) + i * Inches(0.78)
        add_rect(sl, W - Inches(4.7), top + Inches(0.4), Inches(4.2), Inches(0.012), ELEVATED)
        add_text(sl, label, W - Inches(4.7), top,             Inches(4.2), Inches(0.3),
                 font_size=8, color=TEXT_MUT, italic=True, font_name="Georgia")
        add_text(sl, val,   W - Inches(4.7), top + Inches(0.2), Inches(4.2), Inches(0.35),
                 font_size=14, bold=True, color=TEXT_PRI, font_name="Georgia")

    add_slide_num(sl, 10)


# ── Main ───────────────────────────────────────────────────────────────────────
def main():
    prs = new_prs()

    slide_cover(prs)
    slide_concept(prs)
    slide_equipe(prs)
    slide_planning(prs)
    slide_phase(prs, "Phase 1 – Cadrage & Maquettage",       5, "Chapitre III · Phase 1")
    slide_phase(prs, "Phase 2 – Développement",              6, "Chapitre IV · Phase 2")
    slide_phase(prs, "Phase 3 – Tests & Mise en Production", 7, "Chapitre V · Phase 3")
    slide_budget(prs)
    slide_risques(prs)
    slide_bilan(prs)

    out = os.path.join(os.path.dirname(__file__), "BookOne_Dashboard.pptx")
    prs.save(out)
    print(f"✅  Fichier généré : {out}")

if __name__ == "__main__":
    main()
