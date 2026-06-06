from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, FileResponse
from .models import Report
from threat_scenarios.models import ThreatScenario, AttackEvent
from data_monitoring.models import SensorReading, DeviceStatus
from analysis.models import AnalysisResult
from security_mgmt.models import SecurityAlert
import os, csv
from io import StringIO, BytesIO
from datetime import datetime

def generate_pdf_report(report, scenarios, readings, analysis_results, alerts):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.colors import HexColor, white, black
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
    from reportlab.lib.units import inch, cm
    from reportlab.lib.enums import TA_CENTER, TA_LEFT

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)

    DARK = HexColor('#0a0e1a')
    BLUE = HexColor('#00d4ff')
    ORANGE = HexColor('#ff6b35')
    PURPLE = HexColor('#7c3aed')
    GRAY = HexColor('#94a3b8')
    CARD = HexColor('#0f1628')
    WHITE = HexColor('#e2e8f0')
    RED = HexColor('#ef4444')
    GREEN = HexColor('#10b981')

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('title', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=22, textColor=BLUE, spaceAfter=6, alignment=TA_CENTER)
    h2_style = ParagraphStyle('h2', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=14, textColor=BLUE, spaceBefore=14, spaceAfter=6)
    body_style = ParagraphStyle('body', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=WHITE, spaceAfter=4)
    caption_style = ParagraphStyle('caption', parent=styles['Normal'], fontName='Helvetica', fontSize=8, textColor=GRAY, spaceAfter=4)

    story = []

    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("🛡 CyberShield MicroGrid Security Platform", title_style))
    story.append(Paragraph(report.title, ParagraphStyle('sub', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=16, textColor=WHITE, alignment=TA_CENTER, spaceAfter=4)))
    story.append(Paragraph(f"Type: {report.get_report_type_display()} | Generated: {report.generated_at.strftime('%d %B %Y, %H:%M')} | By: {report.generated_by.username if report.generated_by else 'System'}", caption_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=14))

    # Summary
    story.append(Paragraph("Executive Summary", h2_style))
    story.append(Paragraph(f"This report covers the MicroGrid Cyber Security platform status. It includes data on {scenarios.count()} threat scenarios, {readings.count()} sensor readings, {analysis_results.count()} analysis results, and {alerts.count()} security alerts.", body_style))
    story.append(Spacer(1, 0.2*inch))

    # Threat Scenarios
    if report.include_attacks and scenarios.exists():
        story.append(Paragraph("Threat Scenarios", h2_style))
        data = [['Scenario Name', 'MITRE ID', 'Category', 'Severity', 'Status']]
        for s in scenarios[:20]:
            data.append([s.name[:30], s.mitre_technique_id, s.get_attack_category_display()[:20], s.get_severity_display(), s.get_status_display()])
        t = Table(data, colWidths=[4*cm, 2.5*cm, 4*cm, 2.5*cm, 2.5*cm])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PURPLE), ('TEXTCOLOR', (0,0), (-1,0), white),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'), ('FONTSIZE', (0,0), (-1,-1), 8),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [CARD, DARK]),
            ('TEXTCOLOR', (0,1), (-1,-1), WHITE), ('GRID', (0,0), (-1,-1), 0.5, HexColor('#1e2d4a')),
            ('ALIGN', (0,0), (-1,-1), 'LEFT'), ('PADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.2*inch))

    # Monitoring
    if report.include_monitoring and readings.exists():
        story.append(Paragraph("Sensor Readings Summary", h2_style))
        anomalies = readings.filter(is_anomaly=True).count()
        story.append(Paragraph(f"Total Readings: {readings.count()} | Anomalies Detected: {anomalies} | Normal Readings: {readings.count() - anomalies}", body_style))
        story.append(Spacer(1, 0.2*inch))

    # Analysis
    if report.include_analysis and analysis_results.exists():
        story.append(Paragraph("Analysis Results", h2_style))
        data = [['Name', 'Type', 'Correlation', 'Risk Score', 'Date']]
        for r in analysis_results[:15]:
            data.append([r.name[:30], r.get_analysis_type_display(), str(r.correlation_score), str(r.risk_score), r.created_at.strftime('%d %b %Y')])
        t = Table(data, colWidths=[4.5*cm, 4*cm, 2.5*cm, 2.5*cm, 2.5*cm])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), HexColor('#0066ff')), ('TEXTCOLOR', (0,0), (-1,0), white),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'), ('FONTSIZE', (0,0), (-1,-1), 8),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [CARD, DARK]),
            ('TEXTCOLOR', (0,1), (-1,-1), WHITE), ('GRID', (0,0), (-1,-1), 0.5, HexColor('#1e2d4a')),
            ('ALIGN', (0,0), (-1,-1), 'LEFT'), ('PADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t)

    story.append(Spacer(1, 0.3*inch))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=6))
    story.append(Paragraph(f"Confidential — CyberShield MicroGrid Platform — {datetime.now().strftime('%Y')}", caption_style))

    doc.build(story)
    buffer.seek(0)
    return buffer

@login_required
def reports_index(request):
    reports = Report.objects.all().order_by('-generated_at')
    try:
        can_download = request.user.is_staff or request.user.profile.can_download_reports
    except:
        can_download = request.user.is_staff

    return render(request, 'reports/index.html', {'reports': reports, 'can_download': can_download})

@login_required
def generate_report(request):
    if request.method == 'POST':
        title = request.POST.get('title', 'System Report')
        report_type = request.POST.get('report_type', 'security')
        fmt = request.POST.get('format', 'pdf')
        include_attacks = request.POST.get('include_attacks') == 'on'
        include_monitoring = request.POST.get('include_monitoring') == 'on'
        include_analysis = request.POST.get('include_analysis') == 'on'

        report = Report.objects.create(
            title=title, report_type=report_type, format=fmt,
            generated_by=request.user, include_attacks=include_attacks,
            include_monitoring=include_monitoring, include_analysis=include_analysis,
        )

        scenarios = ThreatScenario.objects.all()
        readings = SensorReading.objects.all()
        analysis_results = AnalysisResult.objects.all()
        alerts = SecurityAlert.objects.all()

        if fmt == 'pdf':
            buffer = generate_pdf_report(report, scenarios, readings, analysis_results, alerts)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{title.replace(" ","_")}_report.pdf"'
            return response
        else:
            si = StringIO()
            writer = csv.writer(si)
            writer.writerow(['Report:', title])
            writer.writerow(['Type:', report.get_report_type_display()])
            writer.writerow(['Generated:', report.generated_at.strftime('%d %B %Y %H:%M')])
            writer.writerow([])
            if include_attacks:
                writer.writerow(['THREAT SCENARIOS'])
                writer.writerow(['Name', 'MITRE ID', 'Category', 'Severity', 'Status'])
                for s in scenarios:
                    writer.writerow([s.name, s.mitre_technique_id, s.get_attack_category_display(), s.get_severity_display(), s.get_status_display()])
                writer.writerow([])
            if include_monitoring:
                writer.writerow(['SENSOR READINGS'])
                writer.writerow(['Timestamp', 'Voltage', 'Current', 'Frequency', 'Power (kW)', 'Anomaly'])
                for r in readings[:100]:
                    writer.writerow([r.timestamp.strftime('%d %b %Y %H:%M'), r.voltage, r.current, r.frequency, r.power_kw, r.is_anomaly])
                writer.writerow([])
            if include_analysis:
                writer.writerow(['ANALYSIS RESULTS'])
                writer.writerow(['Name', 'Type', 'Correlation', 'Risk Score', 'Pattern'])
                for r in analysis_results:
                    writer.writerow([r.name, r.get_analysis_type_display(), r.correlation_score, r.risk_score, r.attack_pattern])

            response = HttpResponse(si.getvalue(), content_type='text/csv')
            response['Content-Disposition'] = f'attachment; filename="{title.replace(" ","_")}_report.csv"'
            return response

    return render(request, 'reports/generate.html')

@login_required
def download_report(request, pk):
    report = get_object_or_404(Report, pk=pk)
    try:
        allowed = request.user.is_staff or request.user.profile.can_download_reports
    except:
        allowed = request.user.is_staff

    if not allowed:
        messages.error(request, 'Download permission required. Contact admin.')
        return redirect('reports:index')

    scenarios = ThreatScenario.objects.all()
    readings = SensorReading.objects.all()
    analysis_results = AnalysisResult.objects.all()
    alerts = SecurityAlert.objects.all()

    if report.format == 'pdf':
        buffer = generate_pdf_report(report, scenarios, readings, analysis_results, alerts)
        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{report.title.replace(" ","_")}.pdf"'
    else:
        si = StringIO()
        writer = csv.writer(si)
        writer.writerow(['Report', report.title])
        writer.writerow(['Generated', report.generated_at.strftime('%d %B %Y')])
        response = HttpResponse(si.getvalue(), content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{report.title.replace(" ","_")}.csv"'
    return response