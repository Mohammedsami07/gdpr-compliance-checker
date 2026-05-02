# ================================================
# GDPR Compliance Checker
# By: Mohammed Sami Amanullah
# MSc Cybersecurity Risk Management, Univ of Galway
# ================================================

from colorama import Fore, Style, init
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
import datetime
init(autoreset=True)

# GDPR Articles and their checks
GDPR_CHECKS = [
    {
        "article": "Article 5",
        "title": "Principles of Data Processing",
        "question": "Do you collect only the minimum data necessary for your purpose?",
        "risk": "HIGH",
        "recommendation": "Implement data minimisation — only collect what is strictly necessary."
    },
    {
        "article": "Article 6",
        "title": "Lawful Basis for Processing",
        "question": "Do you have a documented lawful basis for processing personal data (e.g. consent, contract)?",
        "risk": "HIGH",
        "recommendation": "Document your lawful basis for each data processing activity."
    },
    {
        "article": "Article 7",
        "title": "Conditions for Consent",
        "question": "Do you obtain clear, explicit consent from users before collecting their data?",
        "risk": "HIGH",
        "recommendation": "Implement clear opt-in consent mechanisms — pre-ticked boxes are not valid."
    },
    {
        "article": "Article 13",
        "title": "Privacy Notice",
        "question": "Do you provide users with a clear privacy notice explaining how their data is used?",
        "risk": "MEDIUM",
        "recommendation": "Create a clear, plain-language privacy policy accessible to all users."
    },
    {
        "article": "Article 17",
        "title": "Right to Erasure",
        "question": "Can users request deletion of their personal data ('right to be forgotten')?",
        "risk": "HIGH",
        "recommendation": "Implement a data deletion process and respond to requests within 30 days."
    },
    {
        "article": "Article 20",
        "title": "Data Portability",
        "question": "Can users export their personal data in a machine-readable format?",
        "risk": "MEDIUM",
        "recommendation": "Provide data export functionality in formats like JSON or CSV."
    },
    {
        "article": "Article 25",
        "title": "Privacy by Design",
        "question": "Is data protection built into your systems and processes by default?",
        "risk": "MEDIUM",
        "recommendation": "Conduct Privacy Impact Assessments for new systems and features."
    },
    {
        "article": "Article 32",
        "title": "Security of Processing",
        "question": "Do you encrypt personal data both in transit and at rest?",
        "risk": "HIGH",
        "recommendation": "Implement TLS for data in transit and AES-256 encryption for data at rest."
    },
    {
        "article": "Article 33",
        "title": "Breach Notification",
        "question": "Do you have a process to report data breaches to authorities within 72 hours?",
        "risk": "HIGH",
        "recommendation": "Create a Data Breach Response Plan and designate a breach response team."
    },
    {
        "article": "Article 37",
        "title": "Data Protection Officer",
        "question": "Have you appointed a Data Protection Officer (DPO) if required?",
        "risk": "MEDIUM",
        "recommendation": "Assess if a DPO is required for your organisation and appoint one if necessary."
    },
]

def print_banner():
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + "   🔐 GDPR COMPLIANCE CHECKER")
    print(Fore.CYAN + "   By Mohammed Sami Amanullah")
    print(Fore.CYAN + "   MSc Cybersecurity Risk Management, Univ of Galway")
    print(Fore.CYAN + "=" * 60)
    print()
    print(Fore.WHITE + "  This tool checks your organisation's GDPR compliance")
    print(Fore.WHITE + "  Answer each question honestly with yes or no")
    print(Fore.CYAN + "=" * 60 + "\n")

def get_risk_color(risk):
    if risk == "HIGH":
        return Fore.RED
    elif risk == "MEDIUM":
        return Fore.YELLOW
    return Fore.GREEN

def run_checks():
    results = []
    passed = 0
    failed = 0

    print(Fore.CYAN + "  Starting GDPR Compliance Assessment...\n")

    for i, check in enumerate(GDPR_CHECKS, 1):
        risk_color = get_risk_color(check["risk"])

        print(Fore.WHITE + f"  Question {i}/{len(GDPR_CHECKS)}")
        print(risk_color + f"  [{check['risk']} RISK] {check['article']} — {check['title']}")
        print(Fore.WHITE + f"  {check['question']}")

        while True:
            answer = input(Fore.YELLOW + "  Your answer (yes/no): ").strip().lower()
            if answer in ["yes", "no", "y", "n"]:
                break
            print(Fore.RED + "  Please type 'yes' or 'no'")

        compliant = answer in ["yes", "y"]

        if compliant:
            passed += 1
            print(Fore.GREEN + "  ✅ Compliant\n")
        else:
            failed += 1
            print(Fore.RED + f"  ❌ Non-compliant")
            print(Fore.YELLOW + f"  💡 Recommendation: {check['recommendation']}\n")

        results.append({
            "article": check["article"],
            "title": check["title"],
            "question": check["question"],
            "compliant": compliant,
            "risk": check["risk"],
            "recommendation": check["recommendation"] if not compliant else "N/A"
        })

    return results, passed, failed

def get_compliance_level(score):
    if score >= 90:
        return "EXCELLENT", Fore.GREEN
    elif score >= 70:
        return "GOOD", Fore.GREEN
    elif score >= 50:
        return "NEEDS IMPROVEMENT", Fore.YELLOW
    else:
        return "HIGH RISK — URGENT ACTION REQUIRED", Fore.RED

def print_summary(results, passed, failed):
    total = passed + failed
    score = (passed / total) * 100
    level, color = get_compliance_level(score)

    print(Fore.CYAN + "\n" + "=" * 60)
    print(Fore.CYAN + "  📊 COMPLIANCE SUMMARY")
    print(Fore.CYAN + "=" * 60)
    print(Fore.WHITE + f"  Total Checks      : {total}")
    print(Fore.GREEN + f"  Passed            : {passed}")
    print(Fore.RED + f"  Failed            : {failed}")
    print(Fore.WHITE + f"  Compliance Score  : " + color + f"{score:.1f}%")
    print(Fore.WHITE + f"  Compliance Level  : " + color + f"{level}")

    high_risk_fails = [r for r in results if not r["compliant"] and r["risk"] == "HIGH"]
    if high_risk_fails:
        print(Fore.RED + f"\n  ⚠️  {len(high_risk_fails)} HIGH RISK issues require immediate attention!")
        for r in high_risk_fails:
            print(Fore.RED + f"     • {r['article']}: {r['title']}")

    print(Fore.CYAN + "=" * 60 + "\n")
    return score

def save_pdf_report(results, passed, failed, company_name):
    score = (passed / (passed + failed)) * 100
    level, _ = get_compliance_level(score)
    filename = "gdpr_compliance_report.pdf"

    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Title
    title_style = styles["Title"]
    story.append(Paragraph("GDPR Compliance Report", title_style))
    story.append(Spacer(1, 12))

    # Info
    info = f"""
    <b>Organisation:</b> {company_name}<br/>
    <b>Analyst:</b> Mohammed Sami Amanullah<br/>
    <b>Date:</b> {datetime.datetime.now().strftime('%d %B %Y')}<br/>
    <b>Compliance Score:</b> {score:.1f}%<br/>
    <b>Compliance Level:</b> {level}
    """
    story.append(Paragraph(info, styles["Normal"]))
    story.append(Spacer(1, 20))

    # Results table
    story.append(Paragraph("Detailed Assessment Results", styles["Heading2"]))
    story.append(Spacer(1, 10))

    table_data = [["Article", "Title", "Risk", "Status", "Recommendation"]]
    for r in results:
        status = "✓ Compliant" if r["compliant"] else "✗ Non-Compliant"
        rec = r["recommendation"] if not r["compliant"] else "-"
        # Wrap long text
        if len(rec) > 60:
            rec = rec[:60] + "..."
        table_data.append([
            r["article"],
            r["title"][:25] + "..." if len(r["title"]) > 25 else r["title"],
            r["risk"],
            status,
            rec
        ])

    table = Table(table_data, colWidths=[60, 120, 55, 90, 170])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1A3C6E")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F0F4F8")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("PADDING", (0, 0), (-1, -1), 5),
    ]))

    # Colour non-compliant rows red
    for i, r in enumerate(results, 1):
        if not r["compliant"]:
            if r["risk"] == "HIGH":
                table.setStyle(TableStyle([("TEXTCOLOR", (3, i), (3, i), colors.red)]))
            else:
                table.setStyle(TableStyle([("TEXTCOLOR", (3, i), (3, i), colors.orange)]))

    story.append(table)
    story.append(Spacer(1, 20))

    # Footer
    footer = """
    <i>This report was generated by the GDPR Compliance Checker tool.<br/>
    For full legal compliance advice, consult a qualified Data Protection Officer.<br/>
    Reference: EU General Data Protection Regulation (GDPR) 2016/679</i>
    """
    story.append(Paragraph(footer, styles["Normal"]))

    doc.build(story)
    print(Fore.GREEN + f"  ✅ PDF report saved as {filename}")

def main():
    print_banner()

    company_name = input(Fore.WHITE + "  Enter your organisation name: ").strip()
    if not company_name:
        company_name = "Test Organisation"
    print()

    results, passed, failed = run_checks()
    score = print_summary(results, passed, failed)

    print(Fore.CYAN + "  Generating PDF compliance report...")
    save_pdf_report(results, passed, failed, company_name)

    print(Fore.CYAN + "\n" + "=" * 60)
    print(Fore.GREEN + "  ✅ GDPR COMPLIANCE CHECK COMPLETE!")
    print(Fore.CYAN + "=" * 60 + "\n")

if __name__ == "__main__":
    main()