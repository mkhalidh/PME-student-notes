from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable, PageBreak, ListFlowable, ListItem)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

doc = SimpleDocTemplate(
    "PME_Study_Notes_Chapters_3_4_5.pdf",
    pagesize=letter,
    leftMargin=0.85*inch,
    rightMargin=0.85*inch,
    topMargin=0.85*inch,
    bottomMargin=0.85*inch,
)

# ─── Color palette ───────────────────────────────────────────────
NAVY     = colors.HexColor("#1a3a5c")
BLUE     = colors.HexColor("#2563eb")
AMBER    = colors.HexColor("#d97706")
LIGHT_BG = colors.HexColor("#f0f4ff")
YELLOW_BG= colors.HexColor("#fffbeb")
GREEN_BG = colors.HexColor("#f0fdf4")
BORDER   = colors.HexColor("#93c5fd")
GRAY     = colors.HexColor("#6b7280")
WHITE    = colors.white

# ─── Styles ──────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, parent="Normal", **kw):
    return ParagraphStyle(name, parent=base[parent], **kw)

cover_title   = S("CoverTitle", "Title",   fontSize=26, textColor=NAVY,   spaceAfter=6,  alignment=TA_CENTER, fontName="Helvetica-Bold")
cover_sub     = S("CoverSub",              fontSize=13, textColor=AMBER,   spaceAfter=4,  alignment=TA_CENTER)
cover_note    = S("CoverNote",             fontSize=10, textColor=GRAY,    spaceAfter=2,  alignment=TA_CENTER)

ch_title      = S("ChTitle",    "Heading1", fontSize=18, textColor=WHITE,   spaceAfter=0,  spaceBefore=18, fontName="Helvetica-Bold", alignment=TA_LEFT)
sec_title     = S("SecTitle",   "Heading2", fontSize=13, textColor=NAVY,    spaceAfter=4,  spaceBefore=12, fontName="Helvetica-Bold")
subsec_title  = S("SubSec",     "Heading3", fontSize=11, textColor=BLUE,    spaceAfter=3,  spaceBefore=8,  fontName="Helvetica-Bold")

body          = S("Body",       "Normal",   fontSize=10, textColor=colors.HexColor("#111827"), leading=15, spaceAfter=4)
bullet_style  = S("Bullet",     "Normal",   fontSize=10, textColor=colors.HexColor("#111827"), leading=14, leftIndent=14, firstLineIndent=-10, spaceAfter=3)
sub_bullet    = S("SubBullet",  "Normal",   fontSize=9.5, textColor=colors.HexColor("#374151"), leading=13, leftIndent=28, firstLineIndent=-10, spaceAfter=2)
tip_style     = S("Tip",        "Normal",   fontSize=10, textColor=colors.HexColor("#92400e"), leading=14, leftIndent=10, spaceAfter=2)
key_style     = S("Key",        "Normal",   fontSize=10, textColor=colors.HexColor("#1e3a8a"), leading=14, leftIndent=10, spaceAfter=2)

def ch_header(text, color=NAVY):
    data = [[Paragraph(text, ch_title)]]
    t = Table(data, colWidths=[6.8*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("ROUNDEDCORNERS", [6]),
        ("TOPPADDING",    (0,0), (-1,-1), 10),
        ("BOTTOMPADDING", (0,0), (-1,-1), 10),
        ("LEFTPADDING",   (0,0), (-1,-1), 14),
    ]))
    return t

def info_box(title, content_paras, bg=LIGHT_BG, border=BORDER):
    inner = [Paragraph(f"<b>{title}</b>", S("BoxTitle","Normal",fontSize=10,textColor=NAVY,spaceAfter=4,fontName="Helvetica-Bold"))]
    inner += content_paras
    data = [[inner]]
    t = Table(data, colWidths=[6.8*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), bg),
        ("BOX",           (0,0), (-1,-1), 1, border),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING",   (0,0), (-1,-1), 10),
        ("RIGHTPADDING",  (0,0), (-1,-1), 10),
    ]))
    return t

def def_table(rows):
    """Two-column definition table."""
    data = [[Paragraph("<b>Term</b>", S("DH", "Normal", fontSize=9, textColor=WHITE, fontName="Helvetica-Bold")),
             Paragraph("<b>Definition</b>", S("DH", "Normal", fontSize=9, textColor=WHITE, fontName="Helvetica-Bold"))]]
    for term, definition in rows:
        data.append([
            Paragraph(term, S("DT", "Normal", fontSize=9.5, textColor=NAVY, fontName="Helvetica-Bold")),
            Paragraph(definition, S("DD", "Normal", fontSize=9.5, leading=13)),
        ])
    t = Table(data, colWidths=[1.8*inch, 5.0*inch])
    style = [
        ("BACKGROUND",    (0,0), (-1,0),  NAVY),
        ("BACKGROUND",    (0,1), (-1,-1), colors.white),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [colors.white, colors.HexColor("#f8faff")]),
        ("BOX",           (0,0), (-1,-1), 0.5, BORDER),
        ("INNERGRID",     (0,0), (-1,-1), 0.3, colors.HexColor("#dbeafe")),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]
    t.setStyle(TableStyle(style))
    return t

def compare_table(headers, rows, col_widths=None):
    if col_widths is None:
        w = 6.8*inch / len(headers)
        col_widths = [w]*len(headers)
    hdr_style = S("TH","Normal",fontSize=9,textColor=WHITE,fontName="Helvetica-Bold",alignment=TA_CENTER)
    cell_style = S("TC","Normal",fontSize=9.5,leading=13)
    data = [[Paragraph(h, hdr_style) for h in headers]]
    for row in rows:
        data.append([Paragraph(c, cell_style) for c in row])
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0),  NAVY),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [colors.white, colors.HexColor("#f8faff")]),
        ("BOX",           (0,0), (-1,-1), 0.5, BORDER),
        ("INNERGRID",     (0,0), (-1,-1), 0.3, colors.HexColor("#dbeafe")),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    return t

def SP(n=8): return Spacer(1, n)
def HR(): return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e5e7eb"), spaceAfter=6)
def B(text): return Paragraph(f"• {text}", bullet_style)
def SB(text): return Paragraph(f"– {text}", sub_bullet)
def H2(text): return Paragraph(text, sec_title)
def H3(text): return Paragraph(text, subsec_title)
def P(text): return Paragraph(text, body)

# ════════════════════════════════════════════════════════════════
story = []

# ─── COVER PAGE ─────────────────────────────────────────────────
story += [
    Spacer(1, 1.2*inch),
    Paragraph("PME Study Notes", cover_title),
    Spacer(1, 6),
    Paragraph("Chapters 3 · 4 · 5", cover_sub),
    Spacer(1, 20),
]
cover_data = [[
    Paragraph("Chapter 3", S("CL","Normal",fontSize=12,textColor=WHITE,fontName="Helvetica-Bold",alignment=TA_CENTER)),
    Paragraph("Chapter 4", S("CL","Normal",fontSize=12,textColor=WHITE,fontName="Helvetica-Bold",alignment=TA_CENTER)),
    Paragraph("Chapter 5", S("CL","Normal",fontSize=12,textColor=WHITE,fontName="Helvetica-Bold",alignment=TA_CENTER)),
],[
    Paragraph("Organizational Culture &amp; Environment", S("CV","Normal",fontSize=10,textColor=NAVY,alignment=TA_CENTER,leading=14)),
    Paragraph("Managing in a Global Environment", S("CV","Normal",fontSize=10,textColor=NAVY,alignment=TA_CENTER,leading=14)),
    Paragraph("Social Responsibility &amp; Managerial Ethics", S("CV","Normal",fontSize=10,textColor=NAVY,alignment=TA_CENTER,leading=14)),
]]
ct = Table(cover_data, colWidths=[2.2*inch]*3)
ct.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (-1,0), NAVY),
    ("BACKGROUND",    (0,1), (-1,1), LIGHT_BG),
    ("BOX",           (0,0), (-1,-1), 1, BORDER),
    ("INNERGRID",     (0,0), (-1,-1), 0.5, BORDER),
    ("TOPPADDING",    (0,0), (-1,-1), 10),
    ("BOTTOMPADDING", (0,0), (-1,-1), 10),
    ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
]))
story += [ct, Spacer(1, 30),
          Paragraph("Exam Preparation · Key Concepts · Definitions · Quick Revision", cover_note),
          PageBreak()]

# ════════════════════════════════════════════════════════════════
# CHAPTER 3 — ORGANIZATIONAL CULTURE & ENVIRONMENT
# ════════════════════════════════════════════════════════════════
story += [ch_header("Chapter 3  ·  Organizational Culture and Environment"), SP(12)]

story += [H2("1. The Manager: Omnipotent vs. Symbolic"), SP(4)]
story += [compare_table(
    ["View", "Core Idea", "Key Implication"],
    [
        ["<b>Omnipotent</b>", "Managers are directly responsible for an organization's success or failure. Quality of the org = quality of its managers.", "Managers are fully accountable for outcomes."],
        ["<b>Symbolic</b>", "Much of success/failure is due to external forces (economy, competitors, govt policy, technology, previous managers) beyond managerial control.", "Managers symbolize control but cannot fully determine outcomes."],
    ],
    col_widths=[1.5*inch, 2.8*inch, 2.5*inch]
), SP(10)]

story += [H2("2. Organizational Culture"), SP(4),
          info_box("Definition", [
              P("<b>Organizational Culture</b> = A system of shared meanings and common beliefs held by organizational members that determines, in a large degree, how they act towards each other. Often called <i>\"The way we do things around here.\"</i>"),
              P("It consists of: <b>Values, Symbols, Rituals, Myths, and Practices</b>."),
              P("<b>Three key implications:</b> Culture is a <i>perception</i> (subjective) · Culture is <i>shared</i> (not individual) · Culture is <i>descriptive</i> (how things are, not evaluated)."),
          ]), SP(8)]

story += [H3("7 Dimensions of Organizational Culture"), SP(4)]
dim_rows = [
    ("Innovation & Risk Taking", "Degree to which employees are encouraged to be innovative and take risks."),
    ("Attention to Detail", "Degree to which employees are expected to exhibit precision, analysis, and attention to detail."),
    ("Outcome Orientation", "Degree to which managers focus on results/outcomes rather than the process."),
    ("People Orientation", "Degree to which management decisions take into account the effects on people in the org."),
    ("Team Orientation", "Degree to which work is organized around teams rather than individuals."),
    ("Aggressiveness", "Degree to which employees are aggressive and competitive rather than cooperative."),
    ("Stability", "Degree to which organizational decisions and actions emphasize maintaining the status quo."),
]
story += [def_table(dim_rows), SP(10)]

story += [H3("Strong vs. Weak Cultures"), SP(4)]
story += [compare_table(
    ["Aspect", "Strong Culture", "Weak Culture"],
    [
        ["Values",       "Widely shared across all levels",             "Limited to top management only"],
        ["Messages",     "Consistent messages about what's important",  "Contradictory messages"],
        ["History",      "Most employees know company stories/heroes",  "Little knowledge of history"],
        ["Identity",     "Employees strongly identify with culture",    "Little identification"],
        ["Behavior link","Strong link between shared values & behavior","Little connection"],
    ],
    col_widths=[1.6*inch, 2.6*inch, 2.6*inch]
), SP(6),
info_box("Factors Influencing Culture Strength", [
    B("Size of the organization"), B("Age of the organization"),
    B("Rate of employee turnover"), B("Strength of the original/founding culture"),
    B("Clarity of cultural values and beliefs"),
], bg=YELLOW_BG, border=colors.HexColor("#fbbf24")),
SP(6),
info_box("Benefits of a Strong Culture", [
    B("Creates stronger employee commitment to the organization"),
    B("Aids in recruitment and socialization of new employees"),
    B("Fosters higher organizational performance by promoting employee initiative"),
], bg=GREEN_BG, border=colors.HexColor("#86efac")), SP(10)]

story += [H3("Sources & Continuation of Culture"), SP(4),
          P("<b>Sources:</b> The organization's founder (vision/mission) · Past practices (how things were done) · Behavior of top management."),
          P("<b>Continuation:</b> Recruiting like-minded employees who 'fit' · <b>Socialization</b> of new employees to adapt them to the culture."),
          SP(4)]

story += [H3("How Employees Learn Culture"), SP(4)]
story += [def_table([
    ("Stories",           "Narratives of significant events or people that convey the organization's spirit."),
    ("Rituals",           "Repetitive sequences of activities that express and reinforce organizational values."),
    ("Material Symbols",  "Physical assets (office layout, dress code, perks) that distinguish the organization."),
    ("Language",          "Acronyms, jargon, and specific terms/phrases unique to the organization."),
]), SP(10)]

story += [H3("Managerial Decisions Affected by Culture"), SP(4),
compare_table(
    ["Function", "Culture-Shaped Questions"],
    [
        ["Planning",     "How much risk in plans? Individual or team planning? Degree of environmental scanning?"],
        ["Organizing",   "How much autonomy in jobs? Individual or team tasks? How much cross-department interaction?"],
        ["Leading",      "Focus on employee satisfaction? What leadership style fits? Allow constructive disagreement?"],
        ["Controlling",  "External controls or employee self-control? Performance evaluation criteria? Budget deviation consequences?"],
    ],
    col_widths=[1.3*inch, 5.5*inch]
), SP(10)]

story += [H3("Organization Culture Issues"), SP(4)]
story += [compare_table(
    ["Ethical Culture", "Innovative Culture"],
    [
        ["High risk tolerance\nLow-to-moderate aggressiveness\nFocus on means as well as outcomes",
         "Challenge & involvement · Freedom · Trust & openness · Idea time · Playfulness/humor · Conflict resolution · Debates · Risk-taking"],
    ],
    col_widths=[3.4*inch, 3.4*inch]
), SP(6),
info_box("Creating a More Ethical Culture – Manager Suggestions", [
    B("Be a visible role model"), B("Communicate ethical expectations clearly"),
    B("Provide ethics training"), B("Visibly reward ethical acts and punish unethical ones"),
    B("Provide protective mechanisms so employees can report unethical behavior without fear"),
]), SP(10)]

story += [H2("3. The External Environment"), SP(4),
def_table([
    ("External Environment", "All factors and forces outside the organization that affect its performance."),
    ("Specific Environment", "External forces with a direct, immediate impact (customers, competitors, suppliers, public pressure groups)."),
    ("General Environment", "Broad conditions that may affect the org: Economic, Sociocultural, Political/Legal, Demographic, Technological, Global."),
]), SP(6),
H3("Environmental Uncertainty"), SP(4),
P("Determined by two factors:"),
B("<b>Complexity</b> – the number of components in the external environment."),
B("<b>Degree of Change</b> – how dynamic or stable the environment is."),
SP(4)]

story += [compare_table(
    ["", "Stable", "Dynamic"],
    [
        ["<b>Simple</b>",  "Cell 1: Stable & predictable, few similar components. LOWEST uncertainty.",  "Cell 2: Unpredictable, few components in continual change."],
        ["<b>Complex</b>", "Cell 3: Stable but many dissimilar components.",                             "Cell 4: Unpredictable, many dissimilar components in change. HIGHEST uncertainty."],
    ],
    col_widths=[1.0*inch, 2.9*inch, 2.9*inch]
), SP(10)]

story += [H2("4. Stakeholder Relationships"), SP(4),
info_box("Key Concept", [
    P("<b>Stakeholders</b> = Any constituencies in the organization's environment that are affected by the organization's decisions and actions (employees, customers, suppliers, shareholders, competitors, communities, governments, media, etc.)"),
    P("<b>Why manage them?</b> (1) Can lead to improved organizational performance. (2) It is the 'right' thing to do given interdependence."),
]), SP(6),
H3("4-Step Process to Manage Stakeholder Relationships"), SP(4),
P("1. <b>Identify</b> the organization's external stakeholders."),
P("2. <b>Determine</b> the particular interests and concerns of each stakeholder."),
P("3. <b>Decide</b> how critical each external stakeholder is to the organization."),
P("4. <b>Determine how to manage</b> each individual stakeholder relationship."),
SP(6)]

story += [H2("5. Workplace Spirituality"), SP(4),
def_table([
    ("Workplace Spirituality", "The recognition that people have an inner life that nourishes and is nourished by meaningful work taking place in the context of community."),
]), SP(4),
P("<b>Characteristics of a Spiritual Organization:</b> Strong sense of purpose · Focus on individual development · Trust and openness · Employee empowerment · Toleration of employees' expression."),
P("<b>Benefits:</b> Improved productivity · Reduced turnover · Increased creativity · Higher employee satisfaction · Better team and organizational performance."),
SP(4),
info_box("Terms to Know – Chapter 3", [
    P("omnipotent view · symbolic view · organizational culture · strong cultures · socialization · workplace spirituality · external environment · specific environment · general environment · environmental uncertainty · environmental complexity · stakeholders"),
]),
PageBreak()]

# ════════════════════════════════════════════════════════════════
# CHAPTER 4 — MANAGING IN A GLOBAL ENVIRONMENT
# ════════════════════════════════════════════════════════════════
story += [ch_header("Chapter 4  ·  Managing in a Global Environment", colors.HexColor("#164e63")), SP(12)]

story += [H2("1. Global Perspective Attitudes"), SP(4)]
story += [compare_table(
    ["Attitude", "Core View", "Orientation", "Key Drawback"],
    [
        ["<b>Ethnocentric</b>", "Home country has the best work approaches. Parochialistic.", "Home Country", "Inflexibility; social/political backlash; ineffective management."],
        ["<b>Polycentric</b>",  "Host-country managers know best local practices.", "Host Country", "Duplication of work; difficulty maintaining global objectives."],
        ["<b>Geocentric</b>",   "World-oriented; use best people and approaches from anywhere.", "World", "Difficult to achieve; managers need both local and global knowledge."],
    ],
    col_widths=[1.3*inch, 2.2*inch, 1.2*inch, 2.1*inch]
), SP(6),
def_table([("Parochialism", "A narrow, home-country view of the world; seeing the world only from one's own perspective. The main danger of the ethnocentric attitude.")]),
SP(10)]

story += [H2("2. Regional Trading Alliances"), SP(4),
def_table([
    ("European Union (EU)", "Unified economic and trade entity of European nations. Shares a common currency (Euro). Aims for free movement of goods, services, capital, and people."),
    ("NAFTA", "North American Free Trade Agreement – eliminated tariffs, import licensing requirements, and customs fees between the US, Canada, and Mexico."),
    ("CAFTA", "US–Central America Free Trade Agreement."),
    ("Mercosur", "Southern Cone Common Market covering Latin American countries."),
    ("ASEAN", "Association of Southeast Asian Nations – trading alliance of 10 Southeast Asian nations."),
    ("WTO", "World Trade Organization – evolved from GATT in 1995. The only global body dealing with rules of trade among nations. Has 149+ member nations. Monitors and promotes world trade."),
]), SP(10)]

story += [H2("3. Types of International Organizations"), SP(4)]
story += [def_table([
    ("Multinational Corp. (MNC)", "Maintains operations in multiple countries."),
    ("Multidomestic Corp.",       "An MNC that decentralizes management and decisions to the local (host) country."),
    ("Global Company",            "An MNC that centralizes management and decisions in the home country."),
    ("Transnational / Borderless","An MNC that has eliminated geographic structural divisions; organized along business lines reflecting a geocentric attitude."),
    ("Born Globals / INVs",       "Organizations that commit resources (material, people, financing) upfront to doing business in more than one country from the start."),
]), SP(10)]

story += [H2("4. How Organizations Go Global"), SP(4),
P("<b>Spectrum from Minimal to Significant Global Investment:</b>"),
compare_table(
    ["Stage", "Method", "Description"],
    [
        ["Minimal Investment",   "Global Sourcing",         "Purchasing materials/labor from around the world at lowest cost."],
        ["Moderate Investment",  "Exporting",               "Making products at home and selling them abroad."],
        ["Moderate Investment",  "Importing",               "Buying products made abroad to sell at home."],
        ["Moderate Investment",  "Licensing",               "Granting another firm the right to use your brand, technology, or product specs."],
        ["Moderate Investment",  "Franchising",             "Granting another firm the right to use your name and business methods in exchange for fees."],
        ["Significant Investment","Strategic Alliance",      "Partnership between organizations sharing resources/knowledge to develop products or facilities."],
        ["Significant Investment","Joint Venture",           "A specific strategic alliance where partners form a new, separate, independent organization for a business purpose."],
        ["Significant Investment","Foreign Subsidiary",      "Directly investing in a foreign country by setting up a separate, independent production facility or office."],
    ],
    col_widths=[1.6*inch, 1.6*inch, 3.6*inch]
), SP(10)]

story += [H2("5. Managing in the Global Environment"), SP(4),
H3("Legal-Political Environment"), SP(4),
B("Stability or instability of legal and political systems (elections, established procedures)."),
B("Differences in laws across nations affecting business activities and delivery of products/services."),
SP(6),
H3("Economic Environment"), SP(4)]
story += [compare_table(
    ["Market Economy", "Command Economy"],
    [["Resources primarily owned and controlled by the <b>private sector</b>. Market forces (supply & demand) set prices.",
      "All economic decisions are planned by a <b>central government</b>. State controls resources."]],
    col_widths=[3.4*inch, 3.4*inch]
), SP(4),
P("<b>Key monetary factors:</b> Currency exchange rates · Inflation rates · Diverse tax policies."),
SP(6)]

story += [H3("Cultural Environment – Hofstede's 5 Dimensions"), SP(4),
info_box("National Culture", [
    P("<b>National Culture</b> = The values and attitudes shared by individuals from a specific country that shape their behavior and beliefs about what is important. May have <i>more</i> influence on an organization than the organizational culture itself.")
]), SP(6)]
story += [def_table([
    ("Individualism vs. Collectivism", "Individualism: people look after themselves & immediate family. Collectivism: people expect the group to look after them."),
    ("Power Distance",                 "Degree to which people in a society accept unequal distribution of power. High = accept large inequality; Low = demand equality."),
    ("Uncertainty Avoidance",          "How much people tolerate risk and uncertainty. High = prefer structured rules; Low = more comfortable with ambiguity."),
    ("Achievement vs. Nurturing",      "Achievement-oriented = values assertiveness, competition, material success. Nurturing = values relationships, quality of life, cooperation."),
    ("Long-Term vs. Short-Term",       "Long-term: future-oriented values (persistence, thrift). Short-term: past-and-present-oriented values (tradition, fulfilling obligations)."),
]), SP(10),
info_box("Terms to Know – Chapter 4", [
    P("parochialism · ethnocentric · polycentric · geocentric · EU · Euro · NAFTA · ASEAN · WTO · MNC · multidomestic · global company · transnational · born globals · global sourcing · exporting · importing · licensing · franchising · strategic alliances · joint venture · foreign subsidiary · market economy · command economy · national culture"),
]),
PageBreak()]

# ════════════════════════════════════════════════════════════════
# CHAPTER 5 — SOCIAL RESPONSIBILITY & MANAGERIAL ETHICS
# ════════════════════════════════════════════════════════════════
story += [ch_header("Chapter 5  ·  Social Responsibility and Managerial Ethics", colors.HexColor("#3b0764")), SP(12)]

story += [H2("1. What Is Social Responsibility?"), SP(4)]
story += [compare_table(
    ["View", "Who is responsible?", "Core Argument"],
    [
        ["<b>Classical View</b>",      "Stockholders (owners) only.",                   "Management's only responsibility is to maximize profits. Spending on 'social good' unjustifiably raises costs, lowers profits, and raises prices for consumers."],
        ["<b>Socioeconomic View</b>",  "Stockholders AND broader society.",             "Responsibility goes beyond profits to protecting and improving society's welfare. Corporations have a moral duty to become involved in social, legal, and political issues — 'To do the right thing.'"],
    ],
    col_widths=[1.5*inch, 2.0*inch, 3.3*inch]
), SP(10)]

story += [H3("4 Stages of Social Responsibility (Who is Management Responsible To?)"), SP(4)]
story += [compare_table(
    ["Stage", "Stakeholder Focus", "Level of SR"],
    [
        ["Stage 1", "Owners and Management only",          "Lesser"],
        ["Stage 2", "Employees",                           "↑"],
        ["Stage 3", "Constituents in the Specific Environment (customers, suppliers, competitors)", "↑"],
        ["Stage 4", "Broader Society",                     "Greater"],
    ],
    col_widths=[0.9*inch, 3.9*inch, 2.0*inch]
), SP(10)]

story += [H3("Social Obligation vs. Responsiveness vs. Responsibility"), SP(4)]
story += [def_table([
    ("Social Obligation",      "The minimum — a business meets its economic and legal responsibilities and NOTHING MORE."),
    ("Social Responsiveness",  "A firm engages in social actions in RESPONSE to some popular social need (reactive)."),
    ("Social Responsibility",  "A business's INTENTION, beyond legal and economic obligations, to do the right things and act in ways that are good for society (proactive, ethical commitment)."),
]), SP(6)]
story += [compare_table(
    ["Criterion", "Social Responsibility", "Social Responsiveness"],
    [
        ["Major Consideration", "Ethical",          "Pragmatic"],
        ["Focus",               "Ends (outcomes)",  "Means (process)"],
        ["Emphasis",            "Obligation",       "Responses"],
        ["Decision Framework",  "Long-term",        "Medium and short-term"],
    ],
    col_widths=[2.0*inch, 2.4*inch, 2.4*inch]
), SP(10)]

story += [H2("2. Managerial Ethics"), SP(4),
def_table([("Ethics", "Principles, values, and beliefs that define what is RIGHT and WRONG behavior.")]),
SP(8), H3("Factors That Affect Ethical and Unethical Behavior"), SP(4),
P("The model shows: <b>Ethical Dilemma</b> → <b>Stage of Moral Development</b> + four <b>Moderators</b> → <b>Ethical/Unethical Behavior</b>."),
P("<b>The Four Moderators are:</b>"),
B("Individual Characteristics"), B("Issue Intensity"), B("Structural Variables"), B("Organizational Culture"),
SP(8)]

story += [H3("A) Moral Development (Kohlberg's Stages)"), SP(4),
P("Moral development = a measure of independence from outside influences. People progress <i>sequentially</i> through stages; most adults are at Stage 4. There is no guarantee of continued development."),
SP(4)]
story += [compare_table(
    ["Level", "Stage", "Description"],
    [
        ["<b>Preconventional</b>", "Stage 1", "Sticking to rules to avoid physical punishment."],
        ["<b>Preconventional</b>", "Stage 2", "Following rules only when doing so is in your immediate interest."],
        ["<b>Conventional</b>",    "Stage 3", "Living up to what is expected by people close to you."],
        ["<b>Conventional</b>",    "Stage 4", "Maintaining conventional order by fulfilling obligations you have agreed to. (Most adults here — 'Good Corporate Citizen')"],
        ["<b>Principled</b>",      "Stage 5", "Valuing rights of others and upholding absolute values/rights regardless of majority opinion."],
        ["<b>Principled</b>",      "Stage 6", "Following self-chosen ethical principles even if they violate the law."],
    ],
    col_widths=[1.5*inch, 0.9*inch, 4.4*inch]
), SP(10)]

story += [H3("B) Individual Characteristics"), SP(4),
def_table([
    ("Values",       "Basic convictions about what is right or wrong on a broad range of issues."),
    ("Ego Strength",  "A personality measure of the strength of a person's convictions. High ego strength → more likely to resist pressure and act ethically."),
    ("Locus of Control", "The degree to which people believe they control their own life. <b>Internal locus</b>: 'I control my destiny' — more likely to take responsibility. <b>External locus</b>: 'Luck/chance controls outcomes' — more likely to defer to external pressures."),
]), SP(10)]

story += [H3("C) Structural Variables"), SP(4),
P("Organizational characteristics and mechanisms that guide individual ethics:"),
B("Performance appraisal systems (do they reward only results, or also ethical means?)"),
B("Reward allocation systems"),
B("Behaviors (ethical or unethical) of managers — role modelling"),
SP(10)]

story += [H3("D) Issue Intensity (Determinants)"), SP(4)]
story += [compare_table(
    ["Determinant", "The Question It Asks"],
    [
        ["Greatness of Harm",        "How many people will be harmed?"],
        ["Consensus of Wrong",       "How much agreement is there that this action is wrong?"],
        ["Probability of Harm",      "How likely is it that this action will cause harm?"],
        ["Immediacy of Consequences","Will harm be felt immediately?"],
        ["Proximity to Victims",     "How close are the potential victims?"],
        ["Concentration of Effect",  "How concentrated is the effect on the victim(s)?"],
    ],
    col_widths=[2.5*inch, 4.3*inch]
), SP(10)]

story += [H2("3. How Managers Can Improve Ethical Behavior"), SP(4),
info_box("7 Key Actions for Managers", [
    P("1. <b>Hire individuals with high ethical standards.</b>"),
    P("2. <b>Establish codes of ethics</b> and clear decision rules."),
    P("3. <b>Lead by example</b> — model ethical behavior visibly."),
    P("4. <b>Set realistic job goals</b> and include ethics in performance appraisals."),
    P("5. <b>Provide ethics training</b> for all employees."),
    P("6. <b>Conduct independent social audits</b> to verify ethical compliance."),
    P("7. <b>Provide support</b> for individuals facing ethical dilemmas."),
], bg=GREEN_BG, border=colors.HexColor("#86efac")), SP(10),
info_box("Terms to Know – Chapter 5", [
    P("classical view · socioeconomic view · social obligation · social responsiveness · social responsibility · social screening · ethics · values · ego strength · locus of control"),
])]

doc.build(story)
print("PDF created successfully.")