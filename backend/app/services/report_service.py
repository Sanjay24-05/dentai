import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from PIL import Image as PILImage
from app.config import REPORT_DIR

class ReportService:
    @staticmethod
    def generate_pdf(report_data: dict) -> str:
        """
        Generates a professional hospital-style PDF report from diagnostic results.
        Returns:
            The file path to the generated PDF.
        """
        report_id = report_data.get("id", "N/A")
        patient_name = report_data.get("patient_name", "Unknown Patient")
        date_str = report_data.get("created_at", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        health_score = report_data.get("health_score", 100)
        risk_level = report_data.get("overall_risk_level", "Low")
        severity = report_data.get("overall_severity", "Mild")
        is_demo = report_data.get("is_demo", False)
        annotated_img_path = report_data.get("annotated_image_path", "")
        detections = report_data.get("detections", [])

        # Create output path
        pdf_path = os.path.join(REPORT_DIR, f"report_{report_id}.pdf")

        # Document setup
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )

        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'ReportTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=24,
            leading=28,
            textColor=colors.HexColor('#1E3A8A'), # Dark Blue
            spaceAfter=6
        )

        subtitle_style = ParagraphStyle(
            'ReportSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=12,
            textColor=colors.HexColor('#4B5563'),
            spaceAfter=15
        )

        heading2_style = ParagraphStyle(
            'SectionHeader',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=14,
            leading=18,
            textColor=colors.HexColor('#1E3A8A'),
            spaceBefore=12,
            spaceAfter=6,
            keepWithNext=True
        )

        body_style = ParagraphStyle(
            'ReportBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor('#1F2937')
        )

        bold_body_style = ParagraphStyle(
            'ReportBodyBold',
            parent=body_style,
            fontName='Helvetica-Bold'
        )

        badge_style = ParagraphStyle(
            'BadgeText',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            leading=12,
            alignment=TA_CENTER,
            textColor=colors.white
        )

        disclaimer_style = ParagraphStyle(
            'Disclaimer',
            parent=styles['Normal'],
            fontName='Helvetica-Oblique',
            fontSize=7.5,
            leading=10,
            textColor=colors.HexColor('#9CA3AF'),
            alignment=TA_CENTER
        )

        story = []

        # 1. Header Banner/Title
        story.append(Paragraph("DentAI – Clinical Diagnostic Report", title_style))
        demo_pill_str = " (DEMO PREDICTIONS - YOLO NOT INTEGRATED)" if is_demo else ""
        story.append(Paragraph(f"AI-Powered Dental Assistant Analysis{demo_pill_str}", subtitle_style))
        story.append(Spacer(1, 4))

        # 2. Metadata / Patient Details Block
        meta_data = [
            [
                Paragraph("<b>Patient Name:</b>", body_style), Paragraph(patient_name, body_style),
                Paragraph("<b>Report Date:</b>", body_style), Paragraph(date_str, body_style)
            ],
            [
                Paragraph("<b>Report ID:</b>", body_style), Paragraph(report_id, body_style),
                Paragraph("<b>Diagnostic Engine:</b>", body_style), Paragraph("YOLOv8 DentAI (Mock-demo Mode)" if is_demo else "YOLOv8 Active", body_style)
            ]
        ]
        
        meta_table = Table(meta_data, colWidths=[1.2*inch, 2.3*inch, 1.2*inch, 2.3*inch])
        meta_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F3F4F6')),
            ('ALIGN', (0,0), (-1,-1), 'LEFT'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E5E7EB')),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#D1D5DB')),
        ]))
        story.append(meta_table)
        story.append(Spacer(1, 15))

        # 3. Overall Health Summary Table (Health Score / Severity / Risk Level)
        # Determine background colors for badges
        risk_color = '#10B981' if risk_level == "Low" else ('#F59E0B' if risk_level == "Moderate" else '#EF4444')
        sev_color = '#3B82F6' if severity == "Mild" else ('#F59E0B' if severity == "Moderate" else '#EF4444')
        
        summary_data = [
            [
                Paragraph("Oral Health Score", bold_body_style),
                Paragraph("Overall Risk Level", bold_body_style),
                Paragraph("Overall Severity", bold_body_style)
            ],
            [
                Paragraph(f"<font size=20 color='#1E3A8A'><b>{health_score}/100</b></font>", body_style),
                Paragraph(f"<font color='{risk_color}'><b>{risk_level}</b></font>", body_style),
                Paragraph(f"<font color='{sev_color}'><b>{severity}</b></font>", body_style)
            ]
        ]
        
        summary_table = Table(summary_data, colWidths=[2.33*inch, 2.33*inch, 2.33*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#EFF6FF')), # Light blue
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING', (0,0), (-1,-1), 10),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#BFDBFE')),
        ]))
        story.append(summary_table)
        story.append(Spacer(1, 15))

        # 4. Embedded Annotated Image (resizing to fit bounds)
        if annotated_img_path and os.path.exists(annotated_img_path):
            try:
                # Load image dimensions with PIL
                with PILImage.open(annotated_img_path) as pil_img:
                    w, h = pil_img.size
                
                # Goal width: 5.5 inches (396 points), calculate height preserving aspect ratio
                max_width = 396.0
                aspect = h / w
                target_height = max_width * aspect

                # If height is too large, clamp it
                if target_height > 250:
                    target_height = 250
                    max_width = target_height / aspect

                img_flowable = Image(annotated_img_path, width=max_width, height=target_height)
                
                image_table_data = [[img_flowable]]
                image_table = Table(image_table_data, colWidths=[7.0*inch])
                image_table.setStyle(TableStyle([
                    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#000000')), # Draw black behind x-ray like in dashboard
                    ('TOPPADDING', (0,0), (-1,-1), 10),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
                    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#111827')),
                ]))
                
                story.append(Paragraph("Radiographic Findings (Annotated)", heading2_style))
                story.append(image_table)
                story.append(Spacer(1, 15))
            except Exception as e:
                story.append(Paragraph(f"Error embedding annotated scan image: {str(e)}", body_style))
                story.append(Spacer(1, 15))

        # 5. Detected Pathology and Clinical Recommendations (Keep together or block)
        if detections:
            findings_elements = []
            findings_elements.append(Paragraph("Clinical Analysis & Findings", heading2_style))
            
            # Table listing detected items
            table_header = [
                Paragraph("<b>Condition / Disease</b>", bold_body_style),
                Paragraph("<b>Confidence</b>", bold_body_style),
                Paragraph("<b>Severity</b>", bold_body_style),
                Paragraph("<b>Urgency</b>", bold_body_style)
            ]
            
            detect_rows = [table_header]
            for det in detections:
                name = det.get("disease_name", "Unknown")
                tooth_num = det.get("tooth_number")
                tooth_suffix = f" (Tooth {tooth_num})" if tooth_num else ""
                conf = det.get("confidence", 0.0)
                sev = det.get("severity", "Moderate")
                urg = det.get("urgency", "Routine")
                
                detect_rows.append([
                    Paragraph(f"{name}{tooth_suffix}", body_style),
                    Paragraph(f"{conf:.1%}", body_style),
                    Paragraph(sev, body_style),
                    Paragraph(urg, body_style)
                ])

            detect_table = Table(detect_rows, colWidths=[2.5*inch, 1.3*inch, 1.6*inch, 1.6*inch])
            detect_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E5E7EB')),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E5E7EB')),
            ]))
            findings_elements.append(detect_table)
            findings_elements.append(Spacer(1, 15))

            # Recommendations breakdown
            findings_elements.append(Paragraph("Treatment & Preventive Care Plans", heading2_style))
            
            for det in detections:
                name = det.get("disease_name", "Unknown")
                tooth_label = det.get("tooth_label", "")
                title_text = f"{name} – {tooth_label}" if tooth_label else name
                desc = det.get("description", "No details provided.")
                causes = det.get("possible_causes", "N/A")
                treatment = det.get("recommended_treatment", "Consult a dentist.")
                lifestyle = det.get("lifestyle_recommendations", "N/A")
                prevention = det.get("preventive_care", "N/A")

                rec_text = f"""
                <b>Condition: {title_text}</b><br/>
                • <b>Clinical Description:</b> {desc}<br/>
                • <b>Potential Etiology (Causes):</b> {causes}<br/>
                • <b>Recommended Clinical Interventions:</b> {treatment}<br/>
                • <b>Lifestyle Care & Home Management:</b> {lifestyle}<br/>
                • <b>Long-term Preventive Actions:</b> {prevention}<br/>
                """
                findings_elements.append(Paragraph(rec_text, body_style))
                findings_elements.append(Spacer(1, 10))

            story.append(KeepTogether(findings_elements))
        else:
            story.append(Paragraph("Clinical Analysis & Findings", heading2_style))
            story.append(Paragraph("No diagnostic pathologies were identified by DentAI. Continue with standard scheduled preventive dental cleanings.", body_style))
            story.append(Spacer(1, 15))

        # 6. Disclaimer & Footer
        story.append(Spacer(1, 20))
        story.append(Paragraph("<b>Disclaimer:</b> DentAI is an artificial intelligence diagnostic assistant designed to assist clinical workflows. It does not replace professional dental diagnoses, dental radiographs interpretations, or visual checkups by licensed dental practitioners. Final medical decisions should always be made by a qualified dentist.", disclaimer_style))

        # Build Document
        doc.build(story)
        return pdf_path
