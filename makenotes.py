import utils.session
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY

# ── Colour palette ──────────────────────────────────────────────────────────
NAVY    = HexColor("#1B3A6B")
BLUE    = HexColor("#2563EB")
TEAL    = HexColor("#0891B2")
LBLUE   = HexColor("#DBEAFE")
LGRAY   = HexColor("#F1F5F9")
MGRAY   = HexColor("#CBD5E1")
DGRAY   = HexColor("#334155")
YELLOW  = HexColor("#FEF9C3")
GOLD    = HexColor("#D97706")
GREEN   = HexColor("#166534")
LGREEN  = HexColor("#DCFCE7")
PURPLE  = HexColor("#7C3AED")
LPURPL  = HexColor("#EDE9FE")
RED     = HexColor("#991B1B")
LRED    = HexColor("#FEE2E2")

W, H = A4

# ── Document ────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    "Management_Study_Notes.pdf",
    pagesize=A4,
    leftMargin=1.8*cm, rightMargin=1.8*cm,
    topMargin=2*cm,    bottomMargin=2*cm,
)

# ── Styles ──────────────────────────────────────────────────────────────────
ss = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

cover_title = S("CoverTitle",
    fontName="Helvetica-Bold", fontSize=30, textColor=white,
    alignment=TA_CENTER, spaceAfter=8, leading=36)
cover_sub = S("CoverSub",
    fontName="Helvetica", fontSize=13, textColor=HexColor("#BFDBFE"),
    alignment=TA_CENTER, spaceAfter=4)
cover_meta = S("CoverMeta",
    fontName="Helvetica", fontSize=10, textColor=HexColor("#93C5FD"),
    alignment=TA_CENTER)

ch_title = S("ChTitle",
    fontName="Helvetica-Bold", fontSize=18, textColor=white,
    spaceAfter=4, spaceBefore=6, leading=22)
sec_head = S("SecHead",
    fontName="Helvetica-Bold", fontSize=13, textColor=NAVY,
    spaceBefore=14, spaceAfter=4, leading=16)
sub_head = S("SubHead",
    fontName="Helvetica-Bold", fontSize=11, textColor=BLUE,
    spaceBefore=8, spaceAfter=3, leading=13)
body = S("Body",
    fontName="Helvetica", fontSize=10, textColor=DGRAY,
    spaceAfter=5, leading=15, alignment=TA_JUSTIFY)
bullet = S("Bullet",
    fontName="Helvetica", fontSize=10, textColor=DGRAY,
    spaceAfter=3, leading=14, leftIndent=14,
    firstLineIndent=0)
subbullet = S("SubBullet",
    fontName="Helvetica", fontSize=9.5, textColor=DGRAY,
    spaceAfter=2, leading=13, leftIndent=28)
bold_body = S("BoldBody",
    fontName="Helvetica-Bold", fontSize=10, textColor=DGRAY,
    spaceAfter=3, leading=14)
term = S("Term",
    fontName="Helvetica-Bold", fontSize=10, textColor=NAVY,
    spaceAfter=1, leading=13)
defn = S("Defn",
    fontName="Helvetica", fontSize=10, textColor=DGRAY,
    spaceAfter=6, leading=14, leftIndent=12)
note_st = S("Note",
    fontName="Helvetica-Oblique", fontSize=9.5, textColor=GREEN,
    spaceAfter=4, leading=13, leftIndent=8)
exam_st = S("Exam",
    fontName="Helvetica-Bold", fontSize=9.5, textColor=RED,
    spaceAfter=2, leading=13)
toc_st = S("Toc",
    fontName="Helvetica", fontSize=11, textColor=NAVY,
    spaceAfter=5, leading=14)
toc_ch = S("TocCh",
    fontName="Helvetica-Bold", fontSize=12, textColor=NAVY,
    spaceAfter=3, spaceBefore=8, leading=15)

# ── Helpers ─────────────────────────────────────────────────────────────────
def HR(color=MGRAY, thickness=0.8):
    return HRFlowable(width="100%", thickness=thickness, color=color,
                      spaceAfter=6, spaceBefore=2)

def sp(n=6):
    return Spacer(1, n)

def chapter_banner(text, color=NAVY):
    """Coloured banner row acting as chapter header."""
    tbl = Table([[Paragraph(text, ch_title)]], colWidths=[W - 3.6*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("TOPPADDING",    (0,0), (-1,-1), 10),
        ("BOTTOMPADDING", (0,0), (-1,-1), 10),
        ("LEFTPADDING",   (0,0), (-1,-1), 14),
        ("RIGHTPADDING",  (0,0), (-1,-1), 14),
        ("ROUNDEDCORNERS", [6]),
    ]))
    return tbl

def info_box(title, items, bg=LBLUE, title_color=BLUE):
    """Shaded info box with title and bullet items."""
    content = [Paragraph(f"<b>{title}</b>", S("BoxTitle",
        fontName="Helvetica-Bold", fontSize=10.5, textColor=title_color,
        leading=14, spaceAfter=4))]
    for itm in items:
        content.append(Paragraph(f"• {itm}", S("BoxItem",
            fontName="Helvetica", fontSize=10, textColor=DGRAY,
            leading=14, spaceAfter=3, leftIndent=8)))
    tbl = Table([[content]], colWidths=[W - 3.6*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), bg),
        ("TOPPADDING",    (0,0), (-1,-1), 10),
        ("BOTTOMPADDING", (0,0), (-1,-1), 10),
        ("LEFTPADDING",   (0,0), (-1,-1), 12),
        ("RIGHTPADDING",  (0,0), (-1,-1), 12),
        ("BOX",           (0,0), (-1,-1), 1, title_color),
        ("ROUNDEDCORNERS", [4]),
    ]))
    return tbl

def two_col_table(left_items, right_items, header_left="", header_right="",
                  bg_head=NAVY, bg_row=LGRAY, bg_alt=white):
    col_w = (W - 3.6*cm) / 2
    rows = []
    if header_left or header_right:
        rows.append([
            Paragraph(f"<b>{header_left}</b>", S("TH", fontName="Helvetica-Bold",
                fontSize=10, textColor=white, leading=13)),
            Paragraph(f"<b>{header_right}</b>", S("TH2", fontName="Helvetica-Bold",
                fontSize=10, textColor=white, leading=13)),
        ])
    for i, (l, r) in enumerate(zip(left_items, right_items)):
        bg = bg_row if i % 2 == 0 else bg_alt
        rows.append([
            Paragraph(l, S(f"TD{i}L", fontName="Helvetica", fontSize=9.5,
                textColor=DGRAY, leading=13)),
            Paragraph(r, S(f"TD{i}R", fontName="Helvetica", fontSize=9.5,
                textColor=DGRAY, leading=13)),
        ])
    tbl = Table(rows, colWidths=[col_w, col_w])
    ts = [
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("RIGHTPADDING",  (0,0), (-1,-1), 8),
        ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [bg_row, bg_alt]),
    ]
    if header_left or header_right:
        ts += [
            ("BACKGROUND", (0,0), (1,0), bg_head),
            ("TEXTCOLOR",  (0,0), (1,0), white),
        ]
    tbl.setStyle(TableStyle(ts))
    return tbl

def exam_tip(text):
    tbl = Table([[Paragraph(f"⭐ EXAM TIP: {text}", S("ET",
        fontName="Helvetica-Bold", fontSize=9.5, textColor=RED, leading=14))]],
        colWidths=[W - 3.6*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), LRED),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 10),
        ("RIGHTPADDING",  (0,0), (-1,-1), 10),
        ("BOX",           (0,0), (-1,-1), 1, RED),
    ]))
    return tbl

def key_note(text):
    tbl = Table([[Paragraph(f"📌 KEY NOTE: {text}", S("KN",
        fontName="Helvetica-Oblique", fontSize=9.5, textColor=GREEN, leading=14))]],
        colWidths=[W - 3.6*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), LGREEN),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 10),
        ("RIGHTPADDING",  (0,0), (-1,-1), 10),
        ("BOX",           (0,0), (-1,-1), 1, HexColor("#16A34A")),
    ]))
    return tbl

def def_table(terms):
    """Key-term definition table: [(term, definition), ...]"""
    col_w = W - 3.6*cm
    rows = [[
        Paragraph("<b>TERM</b>", S("TH_T", fontName="Helvetica-Bold",
            fontSize=10, textColor=white, leading=13)),
        Paragraph("<b>DEFINITION</b>", S("TH_D", fontName="Helvetica-Bold",
            fontSize=10, textColor=white, leading=13)),
    ]]
    for i, (t, d) in enumerate(terms):
        bg = LGRAY if i % 2 == 0 else white
        rows.append([
            Paragraph(f"<b>{t}</b>", S(f"T{i}", fontName="Helvetica-Bold",
                fontSize=9.5, textColor=NAVY, leading=13)),
            Paragraph(d, S(f"D{i}", fontName="Helvetica", fontSize=9.5,
                textColor=DGRAY, leading=13)),
        ])
    tbl = Table(rows, colWidths=[col_w*0.28, col_w*0.72])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (1,0), NAVY),
        ("TEXTCOLOR",     (0,0), (1,0), white),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [LGRAY, white]),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("RIGHTPADDING",  (0,0), (-1,-1), 8),
        ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    return tbl

# ════════════════════════════════════════════════════════════════════════════
# BUILD STORY
# ════════════════════════════════════════════════════════════════════════════
story = []

# ── COVER ────────────────────────────────────────────────────────────────────
cover_data = [[
    Paragraph("PRINCIPLES OF MANAGEMENT", cover_title),
    sp(4),
    Paragraph("Comprehensive Study Notes", cover_sub),
    sp(2),
    Paragraph("Chapters 1 & 2  •  Robbins & Coulter, 10th Edition", cover_meta),
    sp(2),
    Paragraph("Sir Syed University of Engineering & Technology", cover_meta),
]]
cover_tbl = Table(cover_data, colWidths=[W - 3.6*cm])
cover_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (-1,-1), NAVY),
    ("TOPPADDING",    (0,0), (-1,-1), 50),
    ("BOTTOMPADDING", (0,0), (-1,-1), 50),
    ("LEFTPADDING",   (0,0), (-1,-1), 20),
    ("RIGHTPADDING",  (0,0), (-1,-1), 20),
    ("ROUNDEDCORNERS", [10]),
]))
story.append(cover_tbl)
story.append(sp(18))

# coverage card
topics = [
    ["Chapter 1: Introduction to Management", "Chapter 2: Management History"],
    ["Who Are Managers?", "Historical Background"],
    ["What Is Management? (Efficiency & Effectiveness)", "Classical Approach (Taylor, Gilbreth, Fayol, Weber)"],
    ["What Do Managers Do? (Functions, Roles, Skills)", "Quantitative Approach & TQM"],
    ["What Is an Organization?", "Behavioral Approach & Hawthorne Studies"],
    ["Why Study Management?", "Contemporary Approach (Systems & Contingency)"],
]
tbl_cov = Table(topics, colWidths=[(W - 3.6*cm)/2]*2)
tbl_cov.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (1,0), TEAL),
    ("TEXTCOLOR",     (0,0), (1,0), white),
    ("FONTNAME",      (0,0), (1,0), "Helvetica-Bold"),
    ("FONTSIZE",      (0,0), (-1,-1), 9.5),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LBLUE, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("FONTNAME",      (0,1), (-1,-1), "Helvetica"),
    ("TEXTCOLOR",     (0,1), (-1,-1), DGRAY),
]))
story.append(tbl_cov)
story.append(PageBreak())

# ════════════════════════════════════════════════════════════════════════════
# CHAPTER 1
# ════════════════════════════════════════════════════════════════════════════
story.append(chapter_banner("CHAPTER 1 — Introduction to Management and Organizations", NAVY))
story.append(sp(10))

# ── 1.1 Who Are Managers ────────────────────────────────────────────────────
story.append(Paragraph("1.1  Who Are Managers?", sec_head))
story.append(HR())
story.append(Paragraph(
    "A <b>Manager</b> is someone who <b>coordinates and oversees the work of other people</b> "
    "so that organizational goals can be accomplished. Unlike non-managerial employees who "
    "focus on their own tasks, managers direct the efforts of others.", body))
story.append(sp(6))

story.append(Paragraph("The Three Levels of Management", sub_head))
story.append(def_table([
    ("First-Line Managers",
     "Directly manage non-managerial employees (e.g. supervisors, team leaders). "
     "They are the lowest level of management."),
    ("Middle Managers",
     "Manage the work of first-line managers. They bridge top management and frontline "
     "workers (e.g. department heads, regional managers)."),
    ("Top Managers",
     "Responsible for making organization-wide decisions and setting plans/goals that affect "
     "the entire organization (e.g. CEO, President, VP)."),
]))
story.append(sp(8))
story.append(exam_tip("The management hierarchy (pyramid) goes: Top → Middle → First-Line → Nonmanagerial employees."))
story.append(sp(10))

# ── 1.2 What Is Management ──────────────────────────────────────────────────
story.append(Paragraph("1.2  What Is Management?", sec_head))
story.append(HR())
story.append(Paragraph(
    "<b>Management</b> involves coordinating and overseeing the work activities of others so "
    "that their activities are completed <b>efficiently</b> and <b>effectively</b>.", body))
story.append(sp(6))

story.append(two_col_table(
    ["<b>Efficiency</b> — 'Doing things right'",
     "Focuses on the MEANS (how work is done)",
     "Getting the MOST output for the LEAST input",
     "About minimizing resource waste",
     "Example: producing 100 units using fewer raw materials"],
    ["<b>Effectiveness</b> — 'Doing the right things'",
     "Focuses on the ENDS (what is achieved)",
     "Attaining organizational GOALS",
     "About choosing the correct objectives",
     "Example: producing the product customers actually want"],
    "EFFICIENCY (Means)", "EFFECTIVENESS (Ends)",
))
story.append(sp(6))
story.append(key_note(
    "Management strives for LOW resource waste (high efficiency) AND "
    "HIGH goal attainment (high effectiveness). Both are needed together."))
story.append(sp(10))

# ── 1.3 What Do Managers Do ─────────────────────────────────────────────────
story.append(Paragraph("1.3  What Do Managers Do?", sec_head))
story.append(HR())
story.append(Paragraph(
    "Managers are understood through three lenses: the <b>functions they perform</b>, "
    "the <b>roles they play</b>, and the <b>skills they need</b>.", body))
story.append(sp(8))

# Functions
story.append(Paragraph("A. The Four Management Functions", sub_head))
funcs = [
    ["<b>Planning</b>", "Defining goals, establishing strategies to achieve them, and developing plans to coordinate activities."],
    ["<b>Organizing</b>", "Arranging and structuring work — deciding who does what, how tasks are grouped, and who reports to whom."],
    ["<b>Leading</b>", "Working with and through people: motivating, directing, and handling people to accomplish goals."],
    ["<b>Controlling</b>", "Monitoring performance, comparing it against goals, and correcting any deviations."],
]
func_tbl = Table(funcs, colWidths=[(W-3.6*cm)*0.22, (W-3.6*cm)*0.78])
func_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (0,-1), BLUE),
    ("TEXTCOLOR",     (0,0), (0,-1), white),
    ("FONTNAME",      (0,0), (-1,-1), "Helvetica"),
    ("FONTSIZE",      (0,0), (-1,-1), 10),
    ("ROWBACKGROUNDS",(1,0), (-1,-1), [LBLUE, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
]))
story.append(func_tbl)
story.append(sp(8))
story.append(exam_tip(
    "The four functions — Planning, Organizing, Leading, Controlling — together lead to "
    "achieving the organization's stated purposes. Remember the acronym POLC."))
story.append(sp(10))

# Mintzberg Roles
story.append(Paragraph("B. Mintzberg's 10 Managerial Roles", sub_head))
story.append(Paragraph(
    "Henry Mintzberg identified 10 roles grouped into three categories based on what "
    "managers actually do day-to-day.", body))
story.append(sp(4))

roles_data = [
    [Paragraph("<b>Category</b>", S("RH", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>Role</b>", S("RH2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>What the Manager Does</b>", S("RH3", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("<b>Interpersonal</b>\n(people contact)", S("RC", fontName="Helvetica-Bold", fontSize=9.5, textColor=BLUE, leading=13)),
     Paragraph("Figurehead\nLeader\nLiaison", S("RR", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14)),
     Paragraph("Symbolic head; performs ceremonial duties\nMotivates and directs employees\nMaintains network of outside contacts", S("RR2", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14))],
    [Paragraph("<b>Informational</b>\n(information flow)", S("RC2", fontName="Helvetica-Bold", fontSize=9.5, textColor=TEAL, leading=13)),
     Paragraph("Monitor\nDisseminator\nSpokesperson", S("RR3", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14)),
     Paragraph("Receives and scans information\nTransmits information to insiders\nTransmits info to outsiders", S("RR4", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14))],
    [Paragraph("<b>Decisional</b>\n(decision making)", S("RC3", fontName="Helvetica-Bold", fontSize=9.5, textColor=PURPLE, leading=13)),
     Paragraph("Entrepreneur\nDisturbance handler\nResource allocator\nNegotiator", S("RR5", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14)),
     Paragraph("Initiates change and improvement\nTakes corrective action in crises\nDecides who gets what resources\nRepresents org. in negotiations", S("RR6", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14))],
]
roles_tbl = Table(roles_data, colWidths=[(W-3.6*cm)*0.22, (W-3.6*cm)*0.20, (W-3.6*cm)*0.58])
roles_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (2,0), NAVY),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LBLUE, LGRAY, LPURPL]),
    ("TOPPADDING",    (0,0), (-1,-1), 7),
    ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(roles_tbl)
story.append(sp(10))

# Skills
story.append(Paragraph("C. Katz's Three Essential Managerial Skills", sub_head))
story.append(def_table([
    ("Technical Skills",
     "Knowledge and proficiency in a specific field or task. "
     "Most important for LOWER-LEVEL managers who still do hands-on work."),
    ("Human Skills",
     "The ability to work well with other people — individually and in groups. "
     "Equally important at ALL management levels."),
    ("Conceptual Skills",
     "The ability to think about and conceptualize abstract, complex situations. "
     "Most critical for TOP-LEVEL managers who must see the big picture."),
]))
story.append(sp(6))
story.append(key_note(
    "As you move UP the management hierarchy: Conceptual skills become MORE important, "
    "Technical skills become LESS important. Human skills stay important throughout."))
story.append(sp(10))

# Changing Manager Job
story.append(Paragraph("D. How the Manager's Job Is Changing", sub_head))
story.append(info_box("Four Major Forces Changing Management Today", [
    "Changing Technology (Digitization) → virtual workplaces, mobile workforce, flexible arrangements, empowered employees",
    "Changing Security Threats → risk management, restructured workplaces, globalization concerns",
    "Increased Emphasis on Organizational & Managerial Ethics → redefined values, rebuilding trust, accountability",
    "Increased Competitiveness → customer service, innovation, globalization, efficiency/productivity",
], bg=YELLOW, title_color=GOLD))
story.append(sp(10))

# ── 1.4 What Is an Organization ─────────────────────────────────────────────
story.append(Paragraph("1.4  What Is an Organization?", sec_head))
story.append(HR())
story.append(Paragraph(
    "An <b>Organization</b> is a deliberate arrangement of people assembled to accomplish "
    "some specific purpose that individuals could not accomplish alone.", body))
story.append(sp(6))
story.append(info_box("Three Common Characteristics of All Organizations", [
    "Distinct Purpose — has a clear goal or mission",
    "Composed of People — requires people to do the work",
    "Deliberate Structure — has an intentional arrangement of work roles and responsibilities",
], bg=LBLUE, title_color=BLUE))
story.append(sp(10))

# ── 1.5 Why Study Management ────────────────────────────────────────────────
story.append(Paragraph("1.5  Why Study Management?", sec_head))
story.append(HR())
story.append(info_box("Three Reasons to Study Management", [
    "Universality of Management — good management is needed in ALL organizations (small/large, profit/non-profit, all departments, all levels).",
    "The Reality of Work — you will either manage others or be managed by someone. Understanding management helps in both roles.",
    "Rewards & Challenges — management offers creative, meaningful work and significant monetary rewards, but also real challenges (dealing with diverse people, limited resources, uncertainty).",
], bg=LGREEN, title_color=GREEN))
story.append(sp(10))

# Chapter 1 Key Terms
story.append(Paragraph("Chapter 1 — Key Terms Quick Reference", sub_head))
story.append(def_table([
    ("Manager", "Coordinates & oversees work of others to accomplish organizational goals."),
    ("Management", "Coordinating & overseeing work activities so they are completed efficiently and effectively."),
    ("Efficiency", "Getting the most output for the least input — 'doing things right'."),
    ("Effectiveness", "Attaining organizational goals — 'doing the right things'."),
    ("Planning", "Defining goals and establishing how to achieve them."),
    ("Organizing", "Arranging and structuring work to accomplish goals."),
    ("Leading", "Working with and through people to accomplish goals."),
    ("Controlling", "Monitoring, comparing, and correcting work performance."),
    ("Technical Skills", "Knowledge and proficiency in a specific field."),
    ("Human Skills", "Ability to work well with other people."),
    ("Conceptual Skills", "Ability to think/conceptualize about abstract and complex situations."),
    ("Organization", "Deliberate arrangement of people to accomplish a specific purpose."),
]))
story.append(PageBreak())

# ════════════════════════════════════════════════════════════════════════════
# CHAPTER 2
# ════════════════════════════════════════════════════════════════════════════
story.append(chapter_banner("CHAPTER 2 — Management History", TEAL))
story.append(sp(10))

story.append(Paragraph(
    "Understanding management history helps us see why current practices exist and avoid "
    "repeating past mistakes. The major approaches to management developed over time "
    "in response to real organizational challenges.", body))
story.append(sp(6))

# Overview diagram
overview = [
    [Paragraph("<b>Approach</b>", S("OvH", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>Key Focus</b>", S("OvH2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>Main Contributors</b>", S("OvH3", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("Classical", S("OvA", fontName="Helvetica-Bold", fontSize=9.5, textColor=BLUE, leading=13)),
     Paragraph("Efficiency, structure, standardization", S("Ov1", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Taylor, Gilbreth, Fayol, Weber", S("Ov2", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Quantitative", S("OvB", fontName="Helvetica-Bold", fontSize=9.5, textColor=TEAL, leading=13)),
     Paragraph("Mathematical models, statistics, TQM", S("Ov3", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Operations researchers, Deming", S("Ov4", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Behavioral", S("OvC", fontName="Helvetica-Bold", fontSize=9.5, textColor=PURPLE, leading=13)),
     Paragraph("People, motivation, group dynamics", S("Ov5", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Owen, Munsterberg, Follett, Barnard, Hawthorne", S("Ov6", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Contemporary", S("OvD", fontName="Helvetica-Bold", fontSize=9.5, textColor=RED, leading=13)),
     Paragraph("Systems thinking, situational context", S("Ov7", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Systems theorists, contingency theorists", S("Ov8", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
]
ov_tbl = Table(overview, colWidths=[(W-3.6*cm)*0.22, (W-3.6*cm)*0.42, (W-3.6*cm)*0.36])
ov_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (2,0), NAVY),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LBLUE, LGREEN, LPURPL, LRED]),
    ("TOPPADDING",    (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
]))
story.append(ov_tbl)
story.append(sp(10))

# ── 2.1 Historical Background ───────────────────────────────────────────────
story.append(Paragraph("2.1  Historical Background of Management", sec_head))
story.append(HR())
story.append(Paragraph(
    "Management has been practiced for thousands of years, but it became a formal field "
    "of study only in the late 19th and early 20th centuries.", body))
story.append(sp(4))

story.append(info_box("Early Evidence of Management in History", [
    "Ancient Egypt — building the Pyramids required planning, organizing thousands of workers, and controlling vast resources.",
    "Ancient China — construction of the Great Wall required coordinated management of labour over centuries.",
    "Venetians — used floating warship assembly lines in the 1400s, an early form of production management.",
], bg=YELLOW, title_color=GOLD))
story.append(sp(6))

story.append(Paragraph("Two Key Historical Turning Points", sub_head))
story.append(def_table([
    ("Adam Smith (1776)",
     "Published The Wealth of Nations. Argued for the Division of Labor (job specialization): "
     "breaking work into small, repeated tasks performed by specialists greatly increases productivity."),
    ("Industrial Revolution (late 1700s–1800s)",
     "Substituted machine power for human labor. Created large factories with hundreds of workers — "
     "a scale that required formal management to coordinate. This created the need for management as a discipline."),
]))
story.append(sp(8))
story.append(exam_tip(
    "Adam Smith and the Industrial Revolution are the TWO key historical events that made "
    "formal management necessary. Know both and why they matter."))
story.append(sp(10))

# ── 2.2 Classical Approach ──────────────────────────────────────────────────
story.append(Paragraph("2.2  Classical Approach", sec_head))
story.append(HR())
story.append(Paragraph(
    "The Classical Approach focuses on making organizations and workers as efficient as possible. "
    "It has two branches: <b>Scientific Management</b> and <b>General Administrative Theory</b>.", body))
story.append(sp(8))

story.append(Paragraph("A. Scientific Management", sub_head))
story.append(Paragraph(
    "<b>Frederick Winslow Taylor</b> — known as the 'Father of Scientific Management' — published "
    "<i>Principles of Scientific Management</i> in 1911. His core idea: use scientific methods to "
    "find the single best way to do every job.", body))
story.append(sp(4))

# Taylor's 4 principles
tp = [
    [Paragraph("<b>#</b>", S("TPH", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>Taylor's Scientific Management Principle</b>", S("TPH2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("1", S("TP1", fontName="Helvetica-Bold", fontSize=10, textColor=BLUE, leading=13)),
     Paragraph("Develop a <b>science for each element</b> of an individual's work, replacing old rule-of-thumb methods.", S("TPB1", fontName="Helvetica", fontSize=10, textColor=DGRAY, leading=14))],
    [Paragraph("2", S("TP2", fontName="Helvetica-Bold", fontSize=10, textColor=BLUE, leading=13)),
     Paragraph("<b>Scientifically select, train, teach, and develop</b> the worker (match person to job).", S("TPB2", fontName="Helvetica", fontSize=10, textColor=DGRAY, leading=14))],
    [Paragraph("3", S("TP3", fontName="Helvetica-Bold", fontSize=10, textColor=BLUE, leading=13)),
     Paragraph("<b>Cooperate with workers</b> to ensure work is done according to the scientific principles developed.", S("TPB3", fontName="Helvetica", fontSize=10, textColor=DGRAY, leading=14))],
    [Paragraph("4", S("TP4", fontName="Helvetica-Bold", fontSize=10, textColor=BLUE, leading=13)),
     Paragraph("<b>Divide work equally</b> between management and workers: management takes over planning/thinking; workers execute.", S("TPB4", fontName="Helvetica", fontSize=10, textColor=DGRAY, leading=14))],
]
tp_tbl = Table(tp, colWidths=[(W-3.6*cm)*0.06, (W-3.6*cm)*0.94])
tp_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (1,0), BLUE),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LBLUE, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ("ALIGN",         (0,0), (0,-1), "CENTER"),
]))
story.append(tp_tbl)
story.append(sp(8))

story.append(Paragraph("<b>Frank and Lillian Gilbreth</b>", sub_head))
story.append(def_table([
    ("Focus", "Increasing worker productivity by reducing wasted motion in every task."),
    ("Tool", "Developed the microchronometer — a device to precisely time worker motions and find the most efficient way to perform them."),
    ("Concept", "Identified basic hand/body movements (called therbligs) to analyze and optimize physical work."),
]))
story.append(sp(6))

story.append(info_box("How Today's Managers Use Scientific Management", [
    "Time-and-motion studies to identify the most efficient work methods",
    "Hiring the best-qualified employees for each role",
    "Designing incentive pay systems based on output/performance",
    "Using standardized procedures and job descriptions",
], bg=LGREEN, title_color=GREEN))
story.append(sp(10))

# General Administrative Theory
story.append(Paragraph("B. General Administrative Theory", sub_head))
story.append(Paragraph(
    "While Taylor focused on the shop floor, General Administrative theorists looked at "
    "managing the entire organization.", body))
story.append(sp(4))

story.append(Paragraph("<b>Henri Fayol's 14 Principles of Management</b>", bold_body))
story.append(Paragraph(
    "Fayol, a French mining executive, believed management was a distinct activity that could "
    "be taught. He developed 14 universal principles applicable to all organizations:", body))
story.append(sp(4))

fayol_left = [
    "1. Division of Work — specialization increases efficiency",
    "2. Authority — right to give orders comes with responsibility",
    "3. Discipline — employees must obey and respect rules",
    "4. Unity of Command — each employee receives orders from ONE superior only",
    "5. Unity of Direction — one plan for each group of activities with the same objective",
    "6. Subordination of Individual Interest — org. goals take precedence over personal goals",
    "7. Remuneration — fair pay for services rendered",
]
fayol_right = [
    "8. Centralization — degree to which authority is concentrated",
    "9. Scalar Chain — line of authority from top to bottom",
    "10. Order — people and materials in the right place at the right time",
    "11. Equity — managers should be kind and fair to subordinates",
    "12. Stability of Tenure — low turnover is good for management",
    "13. Initiative — employees should be encouraged to take initiative",
    "14. Esprit de Corps — promoting team spirit builds harmony",
]
col_w = (W - 3.6*cm) / 2
fayol_rows = []
for l, r in zip(fayol_left, fayol_right):
    fayol_rows.append([
        Paragraph(l, S("FL", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
        Paragraph(r, S("FR", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
    ])
f_tbl = Table(fayol_rows, colWidths=[col_w, col_w])
f_tbl.setStyle(TableStyle([
    ("ROWBACKGROUNDS", (0,0), (-1,-1), [LBLUE, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(f_tbl)
story.append(sp(8))

story.append(Paragraph("<b>Max Weber's Bureaucracy</b>", bold_body))
story.append(Paragraph(
    "Weber, a German sociologist, developed the concept of <b>bureaucracy</b> — an ideal, "
    "rational form of organization with these six characteristics:", body))

weber_items = [
    ("Division of Labor", "Jobs broken into simple, routine, well-defined tasks"),
    ("Authority Hierarchy", "Positions organized in a clear chain of command"),
    ("Formal Selection", "People selected based on technical qualifications, not personal connections"),
    ("Formal Rules & Regulations", "Written system of rules and standard operating procedures"),
    ("Impersonality", "Rules applied uniformly — no favoritism based on personalities"),
    ("Career Orientation", "Managers are professional employees, not owners of the units they manage"),
]
story.append(def_table(weber_items))
story.append(sp(6))
story.append(exam_tip(
    "Know both Fayol (14 principles, general administration) and Weber (bureaucracy, 6 features). "
    "Fayol = what managers DO; Weber = how the ORGANIZATION should be structured."))
story.append(sp(10))

# ── 2.3 Quantitative Approach ───────────────────────────────────────────────
story.append(Paragraph("2.3  Quantitative Approach", sec_head))
story.append(HR())
story.append(Paragraph(
    "Also called <b>Operations Research</b> or <b>Management Science</b>. This approach uses "
    "mathematical and statistical tools to improve managerial decision-making.", body))
story.append(sp(6))

story.append(info_box("Key Features of the Quantitative Approach", [
    "Origins: Evolved from WWII — military needed mathematical methods to solve logistics and quality control problems.",
    "Tools used: Statistics, optimization models, information models, computer simulations.",
    "Goal: Improve management decisions by replacing intuition with data and models.",
    "Modern application: Project scheduling, inventory management, quality control, supply chain optimization.",
], bg=LPURPL, title_color=PURPLE))
story.append(sp(8))

story.append(Paragraph("Total Quality Management (TQM)", sub_head))
story.append(Paragraph(
    "TQM is a philosophy driven by customer needs that aims for continuous improvement across "
    "the entire organization. It is part of the quantitative tradition because it uses "
    "data and measurement systematically.", body))
story.append(sp(4))

story.append(info_box("The 6 Core Elements of TQM", [
    "Intense focus on the CUSTOMER — quality is defined by what customers want",
    "Concern for CONTINUAL IMPROVEMENT — never satisfied with current quality",
    "PROCESS-FOCUSED — analyze and improve the processes that produce outcomes",
    "Improvement in the quality of EVERYTHING the organization does",
    "ACCURATE MEASUREMENT — use data and statistics to measure quality",
    "EMPOWERMENT OF EMPLOYEES — involve frontline workers in quality improvement",
], bg=YELLOW, title_color=GOLD))
story.append(sp(10))

# ── 2.4 Behavioral Approach ─────────────────────────────────────────────────
story.append(Paragraph("2.4  Behavioral Approach", sec_head))
story.append(HR())
story.append(Paragraph(
    "<b>Organizational Behavior (OB)</b> is the study of the actions of people at work. "
    "The behavioral approach recognizes that <b>people are the most important asset</b> of an "
    "organization and that management must understand human behavior.", body))
story.append(sp(8))

story.append(Paragraph("A. Early Advocates of OB", sub_head))
story.append(def_table([
    ("Robert Owen\n(late 1700s)",
     "British industrialist who argued that workers are critical organizational assets. "
     "Proposed better working conditions (housing, shorter hours) improve productivity."),
    ("Hugo Munsterberg\n(early 1900s)",
     "Father of industrial psychology. Argued for using psychological tests to select employees "
     "and understanding human behavior to improve motivation."),
    ("Mary Parker Follett\n(early 1900s)",
     "Pioneered the idea that organizations should be based on group ethics and coordination "
     "rather than individual competition. Advocated for worker participation in management."),
    ("Chester Barnard\n(1930s)",
     "Proposed that organizations are social systems requiring cooperation. Introduced the "
     "concept that managers must communicate and that workers choose to accept authority."),
]))
story.append(sp(8))

story.append(Paragraph("B. The Hawthorne Studies (1924–1932)", sub_head))
story.append(Paragraph(
    "Conducted at the <b>Western Electric Company's Hawthorne plant</b>, these studies were "
    "a series of productivity experiments that produced revolutionary — and unexpected — findings.", body))
story.append(sp(4))

haw_data = [
    [Paragraph("<b>What they tested</b>", S("HH", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>What they found</b>", S("HH2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>Conclusion</b>", S("HH3", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("Effect of lighting levels on worker productivity", S("HD1", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Productivity INCREASED even when lighting was made WORSE", S("HD2", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Social factors and attention from researchers mattered more than physical conditions", S("HD3", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Effect of financial incentives and incentive plans", S("HD4", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Incentive plans had LESS effect than expected", S("HD5", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13)),
     Paragraph("Social norms, group standards, and attitudes are stronger motivators than money alone", S("HD6", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
]
haw_tbl = Table(haw_data, colWidths=[(W-3.6*cm)/3]*3)
haw_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (2,0), PURPLE),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LPURPL, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(haw_tbl)
story.append(sp(6))
story.append(key_note(
    "The Hawthorne Studies proved that SOCIAL FACTORS (group norms, attention, belonging) "
    "are more powerful than physical conditions or money in determining worker productivity. "
    "This launched modern OB as a field."))
story.append(sp(10))

# ── 2.5 Contemporary Approach ───────────────────────────────────────────────
story.append(Paragraph("2.5  Contemporary Approach", sec_head))
story.append(HR())
story.append(Paragraph(
    "The contemporary approach integrates insights from all earlier approaches and offers "
    "two powerful frameworks for understanding management.", body))
story.append(sp(8))

story.append(Paragraph("A. The Systems Approach", sub_head))
story.append(Paragraph(
    "A <b>system</b> is a set of interrelated and interdependent parts arranged to produce a "
    "unified whole. Organizations are viewed as systems.", body))
story.append(sp(4))

story.append(two_col_table(
    ["<b>Closed System</b>",
     "NOT influenced by and does NOT interact with the environment",
     "All system input and output is internal",
     "Example: a sealed laboratory experiment",
     "Limitation: unrealistic — no org. is truly closed"],
    ["<b>Open System</b>",
     "Dynamically interacts with its environment",
     "Takes in INPUTS → transforms them → produces OUTPUTS",
     "Example: any real business organization",
     "Receives feedback from the environment to adjust"],
    "CLOSED SYSTEM", "OPEN SYSTEM",
))
story.append(sp(6))

story.append(Paragraph("<b>The Open System Model (Inputs → Transformation → Outputs)</b>", bold_body))
sys_data = [
    [Paragraph("<b>INPUTS</b>", S("SH1", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>TRANSFORMATION PROCESS</b>", S("SH2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>OUTPUTS</b>", S("SH3", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("• Raw Materials\n• Human Resources\n• Capital\n• Technology\n• Information",
               S("SB1", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14)),
     Paragraph("• Employees' Work Activities\n• Management Activities\n• Technology & Operations Methods",
               S("SB2", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14)),
     Paragraph("• Products & Services\n• Financial Results\n• Information\n• Human Results",
               S("SB3", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=14))],
]
sys_tbl = Table(sys_data, colWidths=[(W-3.6*cm)/3]*3)
sys_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (2,0), TEAL),
    ("BACKGROUND",    (0,1), (0,1), LGREEN),
    ("BACKGROUND",    (1,1), (1,1), LBLUE),
    ("BACKGROUND",    (2,1), (2,1), LRED),
    ("TOPPADDING",    (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.8, TEAL),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(sys_tbl)
story.append(sp(6))

story.append(info_box("Three Key Implications of the Systems Approach", [
    "Coordination — all parts of the organization must work together; no department operates independently.",
    "Interdependence — decisions in one area (e.g. production) affect other areas (e.g. finance, marketing).",
    "Environmental adaptation — organizations are NOT self-contained; they must respond to changes in their external environment.",
], bg=LBLUE, title_color=TEAL))
story.append(sp(10))

# Contingency
story.append(Paragraph("B. The Contingency Approach", sub_head))
story.append(Paragraph(
    "Also called the <b>Situational Approach</b>. Core idea: <b>there is no one universally "
    "applicable set of management principles</b>. The best way to manage depends on the "
    "situation — different organizations face different circumstances and need different solutions.", body))
story.append(sp(6))

story.append(Paragraph("Four Popular Contingency Variables", sub_head))
story.append(def_table([
    ("Organization Size",
     "As organizations grow larger, coordination problems multiply. What works in a small "
     "startup will not work in a massive corporation."),
    ("Routineness of Task Technology",
     "Routine/repetitive technologies need different structures and leadership than "
     "customized or non-routine technologies (e.g. factory vs. law firm)."),
    ("Environmental Uncertainty",
     "Stable, predictable environments suit different management styles than rapidly "
     "changing, unpredictable ones. More uncertainty → more flexible management needed."),
    ("Individual Differences",
     "Employees differ in desire for autonomy, growth, tolerance for ambiguity, and "
     "expectations. Effective managers adapt their approach to the individual."),
]))
story.append(sp(6))
story.append(exam_tip(
    "The contingency approach says 'IT DEPENDS.' When asked the best management approach, "
    "the correct answer is: it depends on the situation (size, technology, environment, people)."))
story.append(sp(10))

# Chapter 2 Key Terms
story.append(Paragraph("Chapter 2 — Key Terms Quick Reference", sub_head))
story.append(def_table([
    ("Division of Labor", "Breaking work into narrow, specialized tasks to boost efficiency (also called job specialization)."),
    ("Scientific Management", "Using scientific methods to find the one best way to perform a job (Taylor)."),
    ("Therbligs", "Basic hand/body motions identified by the Gilbreths to analyze and optimize work."),
    ("General Admin. Theory", "Fayol's and Weber's approach focusing on managing the whole organization."),
    ("Bureaucracy", "Weber's ideal organization structure with division of labor, hierarchy, rules, impersonality."),
    ("Quantitative Approach", "Using mathematical/statistical methods to improve managerial decision-making."),
    ("OB", "Organizational Behavior — study of people's actions in the workplace."),
    ("Hawthorne Studies", "1924–1932 Western Electric experiments showing social factors drive productivity."),
    ("System", "Set of interrelated, interdependent parts arranged to produce a unified whole."),
    ("Open System", "System that dynamically interacts with its environment (inputs → process → outputs)."),
    ("Closed System", "System that does NOT interact with its environment (all internal)."),
    ("Contingency Approach", "Management approach stating the best method depends on the situation."),
]))
story.append(sp(14))

# ── FINAL SUMMARY ────────────────────────────────────────────────────────────
story.append(chapter_banner("QUICK REVISION SUMMARY — Both Chapters", HexColor("#374151")))
story.append(sp(10))

summary_rows = [
    [Paragraph("<b>Concept</b>", S("SR0H", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13)),
     Paragraph("<b>One-Line Takeaway</b>", S("SR0H2", fontName="Helvetica-Bold", fontSize=10, textColor=white, leading=13))],
    [Paragraph("Manager vs. Non-manager", S("SR1", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Managers coordinate others; non-managers do their own work.", S("SR1b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Efficiency vs. Effectiveness", S("SR2", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Efficiency = doing things right (least waste); Effectiveness = doing the right things (right goals).", S("SR2b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("POLC Functions", S("SR3", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Planning → Organizing → Leading → Controlling. All four are needed to achieve goals.", S("SR3b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Mintzberg's Roles", S("SR4", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("10 roles in 3 groups: Interpersonal, Informational, Decisional.", S("SR4b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Katz's Skills", S("SR5", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Technical (lower level), Human (all levels), Conceptual (top level).", S("SR5b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Industrial Revolution", S("SR6", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Created large factories that needed formal management for the first time.", S("SR6b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Taylor's Scientific Mgmt.", S("SR7", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Find the ONE best way to do each job using science, not guesswork.", S("SR7b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Fayol's 14 Principles", S("SR8", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Universal management guidelines applicable to all organizations.", S("SR8b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Weber's Bureaucracy", S("SR9", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Ideal organization with division of labor, hierarchy, rules, formal selection, impersonality.", S("SR9b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Hawthorne Studies", S("SR10", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Social norms and group standards drive productivity more than money or physical conditions.", S("SR10b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Systems Approach", S("SR11", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("Organizations are open systems: inputs → transformation → outputs + feedback from environment.", S("SR11b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
    [Paragraph("Contingency Approach", S("SR12", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY, leading=13)),
     Paragraph("No single best management style — it depends on size, technology, environment, and people.", S("SR12b", fontName="Helvetica", fontSize=9.5, textColor=DGRAY, leading=13))],
]
sum_tbl = Table(summary_rows, colWidths=[(W-3.6*cm)*0.30, (W-3.6*cm)*0.70])
sum_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (1,0), HexColor("#374151")),
    ("ROWBACKGROUNDS",(0,1), (-1,-1), [LGRAY, white]),
    ("TOPPADDING",    (0,0), (-1,-1), 7),
    ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ("LEFTPADDING",   (0,0), (-1,-1), 8),
    ("GRID",          (0,0), (-1,-1), 0.4, MGRAY),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
]))
story.append(sum_tbl)

# build
doc.build(story)
print("PDF created successfully.")