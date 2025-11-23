# resume_generator.py
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import HexColor

def generate_resume(data, filename):
    """
    Generates a professional resume PDF using ReportLab.

    Args:
        data (dict): Resume data dictionary with keys:
            'name', 'email', 'phone', 'summary', 'skills',
            'education', 'experience', 'projects'
        filename (str): PDF filename to save.

    Returns:
        str: The filename of the generated PDF.
    """
    pdf = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=40, leftMargin=40,
        topMargin=40, bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # --- Dark Blue color ---
    dark_blue = HexColor("#1F4E79")

    # --- Styles ---
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=dark_blue,
        spaceAfter=12
    )

    section_title = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=15,
        textColor=dark_blue,
        spaceBefore=18,
        spaceAfter=6
    )

    normal_text = ParagraphStyle(
        'NormalText',
        parent=styles['BodyText'],
        fontSize=11,
        spaceAfter=6,
        leading=14
    )

    # --- Content list ---
    content = []

    # --- Name & Contact ---
    content.append(Paragraph(f"<b>{data['name']}</b>", title_style))
    content.append(Paragraph(f"{data['email']} | {data['phone']}", normal_text))
    content.append(HRFlowable(width="100%", color=dark_blue, thickness=1))
    content.append(Spacer(1, 12))

    # --- Summary ---
    content.append(Paragraph("SUMMARY", section_title))
    content.append(Paragraph(data.get("summary", ""), normal_text))

    # --- Skills ---
    content.append(Paragraph("SKILLS", section_title))
    skills_list = ", ".join([skill.strip() for skill in data.get("skills", "").split(",")])
    content.append(Paragraph(skills_list, normal_text))

    # --- Education ---
    content.append(Paragraph("EDUCATION", section_title))
    content.append(Paragraph(data.get("education", ""), normal_text))

    # --- Experience ---
    content.append(Paragraph("EXPERIENCE", section_title))
    content.append(Paragraph(data.get("experience", ""), normal_text))

    # --- Projects ---
    content.append(Paragraph("PROJECTS", section_title))
    content.append(Paragraph(data.get("projects", ""), normal_text))

    # --- Build PDF ---
    pdf.build(content)

    # Return filename for FastAPI/Supabase
    return filename
