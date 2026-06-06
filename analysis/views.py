from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AnalysisResult, AttackPattern
from threat_scenarios.models import ThreatScenario, AttackEvent
from data_monitoring.models import SensorReading
import json
from django.shortcuts import render

def patterns_view(request):
    return render(request, 'analysis/patterns.html')

@login_required
def analysis_index(request):
    results = AnalysisResult.objects.all().order_by('-created_at')
    patterns = AttackPattern.objects.all().order_by('-frequency')
    scenarios = ThreatScenario.objects.all()

    # Stats for charts
    severity_data = {
        'low': scenarios.filter(severity='low').count(),
        'medium': scenarios.filter(severity='medium').count(),
        'high': scenarios.filter(severity='high').count(),
        'critical': scenarios.filter(severity='critical').count(),
    }

    category_counts = {}
    for s in scenarios:
        cat = s.get_attack_category_display()
        category_counts[cat] = category_counts.get(cat, 0) + 1

    return render(request, 'analysis/index.html', {
        'results': results, 'patterns': patterns,
        'severity_data': json.dumps(severity_data),
        'category_data': json.dumps(category_counts),
        'total_scenarios': scenarios.count(),
        'total_results': results.count(),
        'avg_risk': round(sum(r.risk_score for r in results) / max(results.count(), 1), 2),
    })

@login_required
def run_analysis(request):
    if not request.user.is_staff:
        messages.error(request, 'Admin access required.')
        return redirect('analysis:index')
    if request.method == 'POST':
        name = request.POST.get('name', 'Analysis Run')
        analysis_type = request.POST.get('analysis_type', 'correlation')
        scenario_id = request.POST.get('scenario')
        scenario = ThreatScenario.objects.filter(pk=scenario_id).first() if scenario_id else None

        readings = SensorReading.objects.all()
        anomaly_count = readings.filter(is_anomaly=True).count()
        total = readings.count()
        corr_score = round(anomaly_count / max(total, 1), 4)

        result = AnalysisResult.objects.create(
            name=name,
            analysis_type=analysis_type,
            scenario=scenario,
            summary=f"Analysis completed. {anomaly_count} anomalies detected out of {total} readings.",
            correlation_score=corr_score,
            risk_score=round(corr_score * 10, 2),
            attack_pattern="Sequential access pattern detected" if anomaly_count > 0 else "No pattern",
            recommendations="Review IDS rules and update anomaly thresholds." if anomaly_count > 0 else "System appears normal.",
        )
        messages.success(request, f'Analysis "{name}" completed.')
        return redirect('analysis:index')
    scenarios = ThreatScenario.objects.all()
    return render(request, 'analysis/run.html', {'scenarios': scenarios})