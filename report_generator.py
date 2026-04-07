# import os
# from reportlab.platypus import (
#     SimpleDocTemplate,
#     Paragraph,
#     Spacer,
#     Image,
#     Table,
#     TableStyle
# )
# from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
# from reportlab.lib import colors
# from reportlab.lib.pagesizes import A4
# from reportlab.lib.units import inch
# from reportlab.pdfbase.ttfonts import TTFont
# from reportlab.pdfbase import pdfmetrics
# from reportlab.platypus.flowables import HRFlowable
# from reportlab.platypus import KeepTogether
# from reportlab.platypus import Spacer
# from reportlab.platypus import PageBreak
# from reportlab.platypus import FrameBreak
# from reportlab.platypus import ListFlowable
# from reportlab.platypus import ListItem
# from reportlab.platypus import Preformatted
# from reportlab.platypus import BaseDocTemplate
# from reportlab.platypus import Frame
# from reportlab.platypus import PageTemplate
# from reportlab.platypus import NextPageTemplate
# from reportlab.platypus import Flowable
# from reportlab.platypus import Image as RLImage
# from reportlab.platypus import Spacer
# from reportlab.platypus import Paragraph
# from reportlab.platypus import Table
# from reportlab.platypus import TableStyle
# from reportlab.platypus import SimpleDocTemplate
# from reportlab.platypus import Spacer
# from reportlab.platypus import Paragraph
# from reportlab.platypus import Image
# from reportlab.platypus import HRFlowable
# from reportlab.lib.styles import ParagraphStyle
# from reportlab.lib.styles import getSampleStyleSheet
# from reportlab.lib import colors
# from reportlab.lib.pagesizes import A4
# from reportlab.lib.units import inch


# def generate_forensic_report(data):
#     """
#     Expected data dictionary:
#     {
#         user_id,
#         audio_id,
#         prediction,
#         confidence,
#         waveform_path,
#         spectrogram_path
#     }
#     """

#     os.makedirs("reports", exist_ok=True)

#     report_filename = f"AudioShield_Report_{data['audio_id']}.pdf"
#     report_path = os.path.join("reports", report_filename)

#     doc = SimpleDocTemplate(
#         report_path,
#         pagesize=A4,
#         rightMargin=40,
#         leftMargin=40,
#         topMargin=40,
#         bottomMargin=40
#     )

#     elements = []
#     styles = getSampleStyleSheet()

#     # ===============================
#     # HEADER SECTION
#     # ===============================
#     header_style = ParagraphStyle(
#         name="HeaderStyle",
#         parent=styles["Heading1"],
#         alignment=1,  # Center
#         textColor=colors.HexColor("#00a8cc"),
#         fontSize=20,
#         spaceAfter=10
#     )

#     subheader_style = ParagraphStyle(
#         name="SubHeader",
#         parent=styles["Normal"],
#         alignment=1,
#         fontSize=10,
#         textColor=colors.grey
#     )

#     elements.append(Paragraph("AUDIOSHIELD AI FORENSIC CERTIFICATE", header_style))
#     elements.append(Paragraph(
#         f"Neural Voice Verification Report | Document ID: {data['audio_id']}",
#         subheader_style
#     ))
#     elements.append(Spacer(1, 0.3 * inch))
#     elements.append(HRFlowable(width="100%", thickness=1, color=colors.grey))
#     elements.append(Spacer(1, 0.3 * inch))

#     # ===============================
#     # METADATA TABLE
#     # ===============================
#     metadata = [
#         ["User ID:", data["user_id"]],
#         ["Audio Record ID:", data["audio_id"]],
#         ["Analysis Status:", "COMPLETED"],
#         ["Prediction:", data["prediction"]],
#         ["Confidence Level:", f"{data['confidence']}%"]
#     ]

#     table = Table(metadata, colWidths=[150, 300])
#     table.setStyle(TableStyle([
#         ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
#         ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
#         ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
#         ("FONTSIZE", (0, 0), (-1, -1), 10),
#         ("LEFTPADDING", (0, 0), (-1, -1), 8),
#         ("RIGHTPADDING", (0, 0), (-1, -1), 8),
#     ]))

#     elements.append(table)
#     elements.append(Spacer(1, 0.5 * inch))

#     # ===============================
#     # VISUAL ANALYSIS SECTION
#     # ===============================
#     section_style = ParagraphStyle(
#         name="SectionTitle",
#         parent=styles["Heading2"],
#         textColor=colors.HexColor("#003366"),
#         fontSize=14
#     )

#     elements.append(Paragraph("Acoustic Waveform Analysis", section_style))
#     elements.append(Spacer(1, 0.2 * inch))

#     if os.path.exists(data["waveform_path"]):
#         elements.append(Image(data["waveform_path"], width=6 * inch, height=1.5 * inch))

#     elements.append(Spacer(1, 0.5 * inch))

#     elements.append(Paragraph("Neural Spectrogram Density Mapping", section_style))
#     elements.append(Spacer(1, 0.2 * inch))

#     if os.path.exists(data["spectrogram_path"]):
#         elements.append(Image(data["spectrogram_path"], width=6 * inch, height=2 * inch))

#     elements.append(Spacer(1, 0.7 * inch))

#     # ===============================
#     # FINAL VERDICT STAMP
#     # ===============================
#     verdict = data["prediction"]

#     if verdict == "DEEPFAKE":
#         stamp_color = colors.red
#         stamp_text = "FAILED — VOICE MANIPULATION DETECTED"
#     else:
#         stamp_color = colors.green
#         stamp_text = "PASSED — AUTHENTIC VOICE VERIFIED"

#     stamp_style = ParagraphStyle(
#         name="StampStyle",
#         parent=styles["Heading1"],
#         alignment=1,
#         fontSize=16,
#         textColor=stamp_color
#     )

#     elements.append(HRFlowable(width="100%", thickness=2, color=stamp_color))
#     elements.append(Spacer(1, 0.2 * inch))
#     elements.append(Paragraph(stamp_text, stamp_style))
#     elements.append(Spacer(1, 0.2 * inch))
#     elements.append(HRFlowable(width="100%", thickness=2, color=stamp_color))

#     elements.append(Spacer(1, 0.8 * inch))

#     # ===============================
#     # DIGITAL SIGNATURE SECTION
#     # ===============================
#     signature_style = ParagraphStyle(
#         name="Signature",
#         parent=styles["Normal"],
#         fontSize=10,
#         textColor=colors.black
#     )

#     elements.append(Paragraph("Digitally Verified By:", signature_style))
#     elements.append(Spacer(1, 0.1 * inch))
#     elements.append(Paragraph("<b>AudioShield AI Engine v3.0</b>", signature_style))
#     elements.append(Paragraph("Certified Neural Forensic System", signature_style))
#     elements.append(Spacer(1, 0.3 * inch))
#     elements.append(HRFlowable(width=200, thickness=1, color=colors.black))
#     elements.append(Paragraph("Authorized Digital Signature", signature_style))

#     # ===============================
#     # BUILD PDF
#     # ===============================
#     doc.build(elements)

#     return report_path








# import os
# import random
# from datetime import datetime

# from reportlab.platypus import (
#     SimpleDocTemplate,
#     Paragraph,
#     Spacer,
#     Image,
#     Table,
#     TableStyle,
#     HRFlowable
# )
# from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
# from reportlab.lib import colors
# from reportlab.lib.pagesizes import A4
# from reportlab.lib.units import inch
# from reportlab.pdfgen import canvas


# # =====================================================
# # WATERMARK FUNCTION
# # =====================================================
# def add_watermark(c, doc):
#     c.saveState()
#     c.setFont("Helvetica", 60)
#     c.setFillColorRGB(0.9, 0.9, 0.9)
#     c.translate(300, 400)
#     c.rotate(45)
#     c.drawCentredString(0, 0, "AUDIOSHIELD AI")
#     c.restoreState()


# # =====================================================
# # GOVERNMENT STYLE SEAL
# # =====================================================
# def draw_official_seal(c, verdict):
#     c.saveState()

#     # Position (bottom right)
#     x = 450
#     y = 120

#     # Circle
#     if verdict == "DEEPFAKE":
#         c.setStrokeColor(colors.red)
#     else:
#         c.setStrokeColor(colors.green)

#     c.setLineWidth(3)
#     c.circle(x, y, 60)

#     # Inner Text
#     c.setFont("Helvetica-Bold", 10)
#     c.drawCentredString(x, y + 10, "GOVERNMENT")
#     c.drawCentredString(x, y - 5, "AI FORENSIC")
#     c.drawCentredString(x, y - 20, "CERTIFIED")

#     c.restoreState()


# # =====================================================
# # MAIN REPORT FUNCTION
# # =====================================================
# def generate_forensic_report(data):

#     os.makedirs("reports", exist_ok=True)

#     report_filename = f"AudioShield_Report_{data['audio_id']}.pdf"
#     report_path = os.path.join("reports", report_filename)

#     doc = SimpleDocTemplate(
#         report_path,
#         pagesize=A4,
#         rightMargin=40,
#         leftMargin=40,
#         topMargin=40,
#         bottomMargin=40
#     )

#     elements = []
#     styles = getSampleStyleSheet()

#     # ===============================
#     # HEADER
#     # ===============================
#     header_style = ParagraphStyle(
#         name="HeaderStyle",
#         parent=styles["Heading1"],
#         alignment=1,
#         textColor=colors.HexColor("#0077b6"),
#         fontSize=20
#     )

#     subheader_style = ParagraphStyle(
#         name="SubHeader",
#         parent=styles["Normal"],
#         alignment=1,
#         fontSize=10,
#         textColor=colors.grey
#     )

#     elements.append(Paragraph("AUDIOSHIELD AI FORENSIC CERTIFICATE", header_style))
#     elements.append(Spacer(1, 0.1 * inch))
#     elements.append(Paragraph(
#         f"Neural Voice Verification Report | Document ID: {data['audio_id']}",
#         subheader_style
#     ))
#     elements.append(Spacer(1, 0.3 * inch))
#     elements.append(HRFlowable(width="100%", thickness=1, color=colors.grey))
#     elements.append(Spacer(1, 0.3 * inch))

#     # ===============================
#     # METADATA TABLE
#     # ===============================
#     metadata = [
#         ["User ID", data["user_id"]],
#         ["Audio Record ID", data["audio_id"]],
#         ["Analysis Date", datetime.now().strftime("%d-%m-%Y %H:%M:%S")],
#         ["Prediction", data["prediction"]],
#         ["Confidence", f"{data['confidence']}%"]
#     ]

#     table = Table(metadata, colWidths=[150, 320])
#     table.setStyle(TableStyle([
#         ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
#         ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
#         ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
#         ("FONTSIZE", (0, 0), (-1, -1), 10),
#         ("LEFTPADDING", (0, 0), (-1, -1), 8),
#         ("RIGHTPADDING", (0, 0), (-1, -1), 8),
#     ]))

#     elements.append(table)
#     elements.append(Spacer(1, 0.5 * inch))

#     # ===============================
#     # VISUAL SECTION
#     # ===============================
#     section_style = ParagraphStyle(
#         name="SectionTitle",
#         parent=styles["Heading2"],
#         textColor=colors.HexColor("#023e8a"),
#         fontSize=14
#     )

#     elements.append(Paragraph("Acoustic Waveform Analysis", section_style))
#     elements.append(Spacer(1, 0.2 * inch))

#     if os.path.exists(data["waveform_path"]):
#         elements.append(Image(data["waveform_path"], width=6 * inch, height=1.5 * inch))

#     elements.append(Spacer(1, 0.4 * inch))

#     elements.append(Paragraph("Neural Spectrogram Density Mapping", section_style))
#     elements.append(Spacer(1, 0.2 * inch))

#     if os.path.exists(data["spectrogram_path"]):
#         elements.append(Image(data["spectrogram_path"], width=6 * inch, height=2 * inch))

#     elements.append(Spacer(1, 0.7 * inch))

#     # ===============================
#     # FINAL VERDICT
#     # ===============================
#     verdict = data["prediction"]

#     if verdict == "DEEPFAKE":
#         stamp_color = colors.red
#         stamp_text = "FAILED — VOICE MANIPULATION DETECTED"
#     else:
#         stamp_color = colors.green
#         stamp_text = "PASSED — AUTHENTIC VOICE VERIFIED"

#     stamp_style = ParagraphStyle(
#         name="StampStyle",
#         parent=styles["Heading1"],
#         alignment=1,
#         fontSize=16,
#         textColor=stamp_color
#     )

#     elements.append(HRFlowable(width="100%", thickness=2, color=stamp_color))
#     elements.append(Spacer(1, 0.2 * inch))
#     elements.append(Paragraph(stamp_text, stamp_style))
#     elements.append(Spacer(1, 0.2 * inch))
#     elements.append(HRFlowable(width="100%", thickness=2, color=stamp_color))
#     elements.append(Spacer(1, 0.8 * inch))

#     # ===============================
#     # DIGITAL SIGNATURE
#     # ===============================
#     elements.append(Paragraph("Digitally Verified By:", styles["Normal"]))
#     elements.append(Spacer(1, 0.1 * inch))
#     elements.append(Paragraph("<b>AudioShield AI Engine v3.0</b>", styles["Normal"]))
#     elements.append(Paragraph("Certified Neural Forensic System", styles["Normal"]))
#     elements.append(Spacer(1, 0.3 * inch))
#     elements.append(HRFlowable(width=200, thickness=1, color=colors.black))
#     elements.append(Paragraph("Authorized Digital Signature", styles["Normal"]))

#     # ===============================
#     # BUILD PDF WITH WATERMARK + SEAL
#     # ===============================
#     def add_graphics(c, doc):
#         add_watermark(c, doc)
#         draw_official_seal(c, verdict)

#     doc.build(elements, onFirstPage=add_graphics)

#     return report_path





import os
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether,
    PageBreak
)
import matplotlib
matplotlib.use("Agg")   # Non-GUI backend
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
#----------------------------------------------------
# This module generates a forensic PDF report for a given audio analysis result.
#-----------------------------------------------------
def generate_radar_chart(metrics, audio_id):

    labels = [
        "Pitch Variation",
        "Energy Variation",
        "Spectral Naturalness"
    ]

    values = [
        metrics["pitch_variation"],
        metrics["energy_variation"],
        metrics["spectral_flatness"]
    ]

    values += values[:1]  # close the loop

    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(4, 4), subplot_kw=dict(polar=True))

    ax.plot(angles, values, linewidth=2)
    ax.fill(angles, values, alpha=0.25)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_yticklabels([])

    chart_path = f"reports/radar_{audio_id}.png"
    plt.savefig(chart_path, bbox_inches="tight")
    plt.close(fig)

    return chart_path

# =====================================================
# WATERMARK
# =====================================================
def add_watermark(c, doc):
    c.saveState()
    c.setFont("Helvetica", 60)
    c.setFillColorRGB(0.92, 0.92, 0.92)
    c.translate(300, 400)
    c.rotate(45)
    c.drawCentredString(0, 0, "AUDIOSHIELD AI")
    c.restoreState()


# =====================================================
# DRAW PNG STAMP INSTEAD OF CIRCLE
# =====================================================
def draw_stamp_png(c, verdict):
    c.saveState()

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    real_stamp = os.path.join(BASE_DIR, "static/images/real.png")
    fake_stamp = os.path.join(BASE_DIR, "static/images/fake.png")

    stamp_path = fake_stamp if verdict == "DEEPFAKE" else real_stamp

    try:
        c.drawImage(stamp_path, 430, 80, width=120, height=120, mask="auto")
    except Exception as e:
        print("STAMP ERROR:", e)

    c.restoreState()

# =====================================================
# GRAPHICS (WATERMARK & STAMP)
# =====================================================
def add_static_graphics(c, doc, verdict):
    # Watermark
    c.saveState()
    c.setFont("Helvetica", 60)
    c.setFillColorRGB(0.95, 0.95, 0.95)
    c.translate(300, 400)
    c.rotate(45)
    c.drawCentredString(0, 0, "AUDIOSHIELD AI")
    c.restoreState()

    # PNG Stamp
    c.saveState()
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    stamp_file = "fake.png" if verdict == "DEEPFAKE" else "real.png"
    stamp_path = os.path.join(BASE_DIR, "static/images", stamp_file)
    
    if os.path.exists(stamp_path):
        c.drawImage(stamp_path, 430, 50, width=100, height=100, mask="auto")
    c.restoreState()

# =====================================================
# MAIN REPORT GENERATOR
# =====================================================
def generate_forensic_report(data):

    os.makedirs("reports", exist_ok=True)

    report_filename = f"AudioShield_Report_{data['audio_id']}.pdf"
    path = os.path.join("reports", report_filename)

    # Force one-page PDF
    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    elements = []
    styles = getSampleStyleSheet()

    # ---------------------------------------------------
    # HEADER
    # ---------------------------------------------------
    title_style = ParagraphStyle(
        "Title",
        parent=styles["Heading1"],
        alignment=1,
        fontSize=20,
        textColor=colors.HexColor("#0077b6")
    )

    sub_style = ParagraphStyle(
        "Sub",
        parent=styles["Normal"],
        alignment=1,
        fontSize=10,
        textColor=colors.grey
    )

    elements.append(Paragraph("AUDIOSHIELD AI FORENSIC CERTIFICATE", title_style))
    elements.append(Spacer(1, 0.1 * inch))
    elements.append(Paragraph(
        f"Neural Voice Verification Report | Document ID: {data['audio_id']}",
        sub_style
    ))
    elements.append(Spacer(1, 0.2 * inch))
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.grey))
    elements.append(Spacer(1, 0.2 * inch))

    # ---------------------------------------------------
    # METADATA TABLE
    # ---------------------------------------------------
    metadata = [
        ["User ID", data["user_id"]],
        ["Audio Record ID", data["audio_id"]],
        ["Analysis Date", datetime.now().strftime("%d-%m-%Y %H:%M:%S")],
        ["Prediction", data["prediction"]],
        ["Confidence", f"{data['confidence']}%"]
    ]

    table = Table(metadata, colWidths=[150, 300])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 0.3 * inch))

    # ---------------------------------------------------
    # WAVEFORM + SPECTROGRAM (reduced size to fit 1 page)
    # ---------------------------------------------------
    sec_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#023e8a")
    )

    if os.path.exists(data["waveform_path"]):
        elements.append(Paragraph("Acoustic Waveform Analysis", sec_style))
        elements.append(Spacer(1, 0.1 * inch))
        elements.append(Image(data["waveform_path"], width=5.5 * inch, height=1.2 * inch))
        elements.append(Spacer(1, 0.2 * inch))

    if os.path.exists(data["spectrogram_path"]):
        elements.append(Paragraph("Neural Spectrogram Density Mapping", sec_style))
        elements.append(Spacer(1, 0.1 * inch))
        elements.append(Image(data["spectrogram_path"], width=5.5 * inch, height=1.6 * inch))
        elements.append(Spacer(1, 0.2 * inch))

    # ---------------------------------------------------
    # FINAL VERDICT
    # ---------------------------------------------------
    verdict = data["prediction"]

    if verdict == "DEEPFAKE":
        color = colors.red
        text = "FAILED — VOICE MANIPULATION DETECTED"
    else:
        color = colors.green
        text = "PASSED — AUTHENTIC VOICE VERIFIED"

    verdict_style = ParagraphStyle(
        "Verdict",
        parent=styles["Heading1"],
        alignment=1,
        fontSize=16,
        textColor=color
    )

    elements.append(HRFlowable(width="100%", thickness=2, color=color))
    elements.append(Spacer(1, 0.1 * inch))
    elements.append(Paragraph(text, verdict_style))
    elements.append(Spacer(1, 0.1 * inch))
    elements.append(HRFlowable(width="100%", thickness=2, color=color))
    elements.append(Spacer(1, 0.4 * inch))

    # ===============================
    # FORENSIC SOURCE ANALYSIS
    # ===============================

    if data["prediction"] == "DEEPFAKE":

        elements.append(PageBreak())

        elements.append(Paragraph("Deepfake Source Classification", sec_style))
        elements.append(Spacer(1, 0.3 * inch))

        elements.append(Paragraph(
            f"<b>Detected Source:</b> {data['fake_reason']}",
            styles["Normal"]
        ))

        elements.append(Spacer(1, 0.3 * inch))

        # Metrics Table
        metrics = data["forensic_metrics"]

        metrics_table_data = [
            ["Pitch Variation", f"{metrics['pitch_variation']}"],
            ["Energy Variation", f"{metrics['energy_variation']}"],
            ["Spectral Naturalness", f"{metrics['spectral_flatness']}"]
        ]

        metrics_table = Table(metrics_table_data, colWidths=[200, 150])
        metrics_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke)
        ]))

        elements.append(metrics_table)
        elements.append(Spacer(1, 0.5 * inch))

        # Generate Radar Chart
        radar_path = generate_radar_chart(metrics, data["audio_id"])

        if os.path.exists(radar_path):
            elements.append(Image(radar_path, width=4 * inch, height=4 * inch))

        elements.append(Spacer(1, 0.5 * inch))

        # Explanation Paragraph
        if data["fake_reason"] == "AI_CLONED":
            explanation = """
            The analyzed waveform exhibits consistent pitch stability,
            uniform energy distribution, and reduced spectral irregularities.
            These characteristics strongly align with AI-generated voice cloning systems.
            """
        else:
            explanation = """
            The analyzed waveform demonstrates natural pitch breaks,
            variable energy patterns, and organic spectral inconsistencies.
            These characteristics are indicative of human voice imitation.
            """

        elements.append(Paragraph(explanation, styles["Normal"]))


    # ---------------------------------------------------
    # DIGITAL SIGNATURE BLOCK (with controlled spacing)
    # ---------------------------------------------------
    sign_block = [
        Paragraph("Digitally Verified By:", styles["Normal"]),
        Spacer(1, 0.05 * inch),
        Paragraph("<b>AudioShield AI Engine v3.0</b>", styles["Normal"]),
        Paragraph("Certified Neural Forensic System", styles["Normal"]),
        Spacer(1, 0.15 * inch),
        HRFlowable(width=180, thickness=1, color=colors.black),
        Paragraph("Authorized Digital Signature", styles["Normal"]),
        Spacer(1, 0.2 * inch)
    ]

    elements.append(KeepTogether(sign_block))

    # ---------------------------------------------------
    # BUILD PDF WITH WATERMARK + PNG STAMP
    # ---------------------------------------------------
    def draw_all(c, doc):
        add_watermark(c, doc)
        draw_stamp_png(c, verdict)

    doc.build(elements, onFirstPage=draw_all)

    return path
