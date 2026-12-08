from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm

def build_pdf_report(history):
    buffer=BytesIO()
    doc=SimpleDocTemplate(buffer,pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=16*mm,bottomMargin=16*mm)
    styles=getSampleStyleSheet()
    title=ParagraphStyle("CyvoraTitle",parent=styles["Title"],textColor=colors.HexColor("#527BFF"),fontSize=22,spaceAfter=5)
    story=[Paragraph("CYVORA Security Report",title),Paragraph("See the Threat. Stop the Risk.",styles["Normal"]),Spacer(1,8*mm)]
    story.append(Paragraph(f"Generated report · {len(history)} scan(s) in this session",styles["Heading2"]))
    rows=[["Timestamp","Type","Risk","Score","Target"]]
    for item in history[:100]:
        target=str(item.get("target","")).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        rows.append([item.get("timestamp",""),item.get("type",""),item.get("risk",""),str(item.get("score","")),Paragraph(target[:100],styles["BodyText"])])
    table=Table(rows,colWidths=[34*mm,22*mm,20*mm,15*mm,85*mm],repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#10182B")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.35,colors.HexColor("#CBD3E2")),("VALIGN",(0,0),(-1,-1),"TOP"),("FONTSIZE",(0,0),(-1,-1),7),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F1F4FA")]),("PADDING",(0,0),(-1,-1),5)]))
    story.extend([table,Spacer(1,8*mm),Paragraph("Important: CYVORA uses explainable heuristic checks. This report is indicative and does not certify that content is safe or malicious.",styles["Italic"])])
    doc.build(story)
    return buffer.getvalue()
