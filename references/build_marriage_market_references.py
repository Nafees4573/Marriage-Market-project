#!/usr/bin/env python3
"""Build a print-ready PDF from the repository's marriage-market bibliography.

Usage:
    python -m pip install reportlab
    python references/build_marriage_market_references.py

The output is references/marriage_market_references.pdf. Entries are transcribed
from the supplied bibliography and have not all been independently verified.
"""
from __future__ import annotations

from pathlib import Path
from urllib.parse import quote_plus

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak
)

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "marriage_market_references.pdf"

REFERENCES = [
    'Afridi, F., Mahajan, K., & Sangwan, N. (2022). Matrimonial Penalties on Working Women in Urban India. Working Paper, Indian Statistical Institute.',
    'Agrawal, A. (2015). Cyber-matchmaking among Indians: Re-arranging marriage and doing “kin work”. Asian Journal of Social Science, 43(1), 23–48.',
    'Akerlof, G. A. (1970). The market for “lemons”: Quality uncertainty and the market mechanism. The Quarterly Journal of Economics, 84(3), 488–500.',
    'Angelucci, M., & Bennett, D. (2017). Assortative matching under asymmetric information: Evidence from Malawi. AEA Papers and Proceedings, 107, 105–110.',
    'Arcidiacono, P., Beauchamp, A., & Spenner, G. (2016). Terms of endearment: An equilibrium model of sex and matching. Quantitative Economics, 7(1), 239–281.',
    'Banerjee, A., Duflo, E., Ghatak, M., & Lafortune, J. (2013). Marry for what? Caste and mate selection in modern India. American Economic Journal: Applied Economics, 5(2), 33–72.',
    'Becker, G. S. (1973). A theory of marriage: Part I. Journal of Political Economy, 81(4), 813–846.',
    'Becker, G. S. (1981). A Treatise on the Family. Harvard University Press.',
    'Cheong, I. (2026). Would You Marry Superintelligence? arXiv preprint arXiv:2607.00120.',
    'Gale, D., & Shapley, L. S. (1962). College admissions and the stability of marriage. The American Mathematical Monthly, 69(1), 9–15.',
    'Giddens, A. (1992). The Transformation of Intimacy: Sexuality, Love and Eroticism in Modern Societies. Stanford University Press.',
    'Guha, A. (2024). Cross-sibling linkages in the Indian marriage market. SSRN Electronic Journal, 7670044.',
    'Han, B.-C. (2012). The Agony of Eros. MIT Press.',
    'Kashyap, R., Esteve, A., & Garcia-Roman, J. (2015). Potential (mis)match? Marriage markets amidst socio-demographic change in India, 2005–2050. Demography, 52(1), 183–208.',
    'Kaur, R., & Dhanda, P. (2013). Marriage websites and the new Indian marriage. Economic and Political Weekly, 48(8), 62–72.',
    'Rasul, I. (2002). The Economics of Marriage and Cohabitation. Working Paper, University College London.',
    'Shimer, R., & Smith, L. (2000). Assortative matching with search frictions. Econometrica, 68(2), 343–369.',
    'Williams, A. (2021). Not My Type: Automating Inequality in Dating Apps. Oxford University Press.',
]


def scholar_url(reference: str) -> str:
    return "https://scholar.google.com/scholar?q=" + quote_plus(reference)


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d9e2e8"))
    canvas.line(20 * mm, 16 * mm, A4[0] - 20 * mm, 16 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#647789"))
    canvas.drawString(20 * mm, 11 * mm, "Marriage-market bibliography · user-supplied citations")
    canvas.drawRightString(A4[0] - 20 * mm, 11 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf() -> None:
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4,
        rightMargin=21 * mm, leftMargin=21 * mm,
        topMargin=20 * mm, bottomMargin=23 * mm,
        title="Marriage Market References",
        author="Nafees4573/Nafees project",
        subject="User-supplied bibliography on marriage markets",
    )
    base = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=22, leading=27, textColor=colors.HexColor("#173b53"),
        alignment=TA_LEFT, spaceAfter=8,
    )
    note_style = ParagraphStyle(
        "NoteCustom", parent=base["BodyText"], fontSize=9, leading=13,
        textColor=colors.HexColor("#594716"), backColor=colors.HexColor("#fff6df"),
        borderColor=colors.HexColor("#e5b34b"), borderWidth=0.7,
        borderPadding=8, spaceBefore=5, spaceAfter=14,
    )
    ref_style = ParagraphStyle(
        "Reference", parent=base["BodyText"], fontName="Helvetica",
        fontSize=9.6, leading=14, textColor=colors.HexColor("#263746"),
        leftIndent=13, firstLineIndent=-13, spaceAfter=10, alignment=TA_LEFT,
    )
    link_style = ParagraphStyle(
        "Link", parent=base["BodyText"], fontSize=8, leading=10,
        textColor=colors.HexColor("#226b91"), leftIndent=13, spaceAfter=12,
    )

    story = [
        Paragraph("Marriage Market References", title_style),
        Paragraph(
            "Bibliography supplied by the repository owner. Citation metadata "
            "and the accuracy of each title, author list, year, and publication "
            "detail have not all been independently verified. Use the search "
            "links to check publisher, journal, university, or repository records "
            "before citing. The search links are discovery aids, not endorsements.",
            note_style,
        ),
    ]
    for number, reference in enumerate(REFERENCES, start=1):
        url = scholar_url(reference)
        escaped = (reference.replace("&", "&amp;").replace("<", "&lt;")
                   .replace(">", "&gt;"))
        story.append(KeepTogether([
            Paragraph(f"{number}. {escaped}", ref_style),
            Paragraph(f'<link href="{url}">Search for source record</link>', link_style),
        ]))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    build_pdf()
