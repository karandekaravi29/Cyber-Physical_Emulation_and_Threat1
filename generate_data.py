#!/usr/bin/env python
"""
Run: python generate_data.py
Populates the database with realistic sample data.
"""
import os
import sys
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'microgrid.settings')
django.setup()

from django.contrib.auth.models import User
from django.utils import timezone
from microgrid_config.models import DistributedGenerator, Load, Controller, MicrogridConfig
from cyber_network.models import NetworkTopology, NetworkNode, TrafficSimulation
from threat_scenarios.models import ThreatScenario, AttackEvent
from data_monitoring.models import SensorReading, DeviceStatus
from analysis.models import AnalysisResult, AttackPattern
from security_mgmt.models import IDSRule, AnomalyDetectionConfig, RedundancyMechanism, SecurityAlert
from reports.models import Report
from accounts.models import UserProfile

print("Creating admin user...")
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@microgrid.com', 'Admin@123')
    UserProfile.objects.create(user=admin, organization='MicroGrid Security Corp')
    print("  Admin: admin / Admin@123")

print("Creating test user...")
if not User.objects.filter(username='testuser').exists():
    user = User.objects.create_user('testuser', 'user@microgrid.com', 'User@123')
    UserProfile.objects.create(user=user, phone='+91-9876543210', organization='Test Org')
    print("  User: testuser / User@123")

admin = User.objects.get(username='admin')

print("Creating Distributed Generators...")
dg_data = [
    ('Solar PV Array 1', 'solar', 150.0, 415.0, 50.0, 'Zone A - North', 'active'),
    ('Wind Turbine 1', 'wind', 200.0, 400.0, 50.0, 'Zone B - East', 'active'),
    ('Diesel Gen 1', 'diesel', 100.0, 415.0, 50.0, 'Zone C - South', 'inactive'),
    ('Battery Storage 1', 'battery', 50.0, 400.0, 50.0, 'Central Hub', 'active'),
    ('Solar PV Array 2', 'solar', 120.0, 415.0, 50.0, 'Zone D - West', 'active'),
    ('Hydro Generator', 'hydro', 300.0, 11000.0, 50.0, 'River Site', 'fault'),
]
dgs = []
for name, t, p, v, f, loc, s in dg_data:
    dg, _ = DistributedGenerator.objects.get_or_create(name=name, defaults={
        'dg_type': t, 'rated_power_kw': p, 'voltage_v': v, 'frequency_hz': f,
        'location': loc, 'status': s, 'created_by': admin
    })
    dgs.append(dg)

print("Creating Loads...")
load_data = [
    ('Residential Block A', 'residential', 45.0, 1),
    ('Commercial Center', 'commercial', 120.0, 2),
    ('Industrial Plant 1', 'industrial', 200.0, 2),
    ('Hospital (Critical)', 'critical', 80.0, 1),
    ('Street Lighting', 'residential', 15.0, 3),
]
loads = []
for name, t, p, pr in load_data:
    load, _ = Load.objects.get_or_create(name=name, defaults={
        'load_type': t, 'power_demand_kw': p, 'priority': pr,
        'connected_dg': random.choice(dgs), 'status': 'active'
    })
    loads.append(load)

print("Creating Controllers...")
ctrl_data = [
    ('Primary Controller', 'Microgrid Central Controller', 'dnp3', '192.168.1.10', 20000, 415.0, 50.0),
    ('Secondary Controller', 'Backup Controller', 'modbus', '192.168.1.11', 502, 400.0, 50.0),
    ('DG Controller 1', 'Solar MPPT Controller', 'iec61850', '192.168.1.20', 61850, 415.0, 50.0),
    ('SCADA Server', 'SCADA HMI', 'dnp3', '192.168.1.100', 20001, 415.0, 50.0),
]
ctrls = []
for name, ct, proto, ip, port, vs, fs in ctrl_data:
    c, _ = Controller.objects.get_or_create(name=name, defaults={
        'controller_type': ct, 'protocol': proto, 'ip_address': ip, 'port': port,
        'voltage_setpoint': vs, 'frequency_setpoint': fs, 'is_active': True
    })
    ctrls.append(c)

print("Creating Network Topologies...")
topos = []
for name, proto, nodes, lat, bw, topo_t in [
    ('Control Network', 'dnp3', 8, 5.0, 100.0, 'star'),
    ('Field Network', 'modbus', 12, 15.0, 10.0, 'ring'),
    ('Corporate Network', 'tcp_ip', 20, 2.0, 1000.0, 'mesh'),
]:
    t, _ = NetworkTopology.objects.get_or_create(name=name, defaults={
        'protocol': proto, 'num_nodes': nodes, 'latency_ms': lat,
        'bandwidth_mbps': bw, 'topology_type': topo_t, 'is_active': True
    })
    topos.append(t)

print("Creating Threat Scenarios...")
scenario_data = [
    ('DNP3 Replay Attack', 'Attacker replays captured DNP3 packets', 'execution', 'T1200', 'Hardware Additions', 'single', 'high', 'Primary Controller'),
    ('Firmware Manipulation', 'Malicious firmware update to DG unit', 'persistence', 'T1542', 'Pre-OS Boot', 'multi', 'critical', 'Solar PV DG'),
    ('Man-in-the-Middle', 'MITM on control network', 'collection', 'T1557', 'Adversary-in-the-Middle', 'single', 'high', 'Control Network'),
    ('Denial of Service', 'Flood SCADA server with packets', 'impact', 'T1499', 'Endpoint Denial of Service', 'single', 'critical', 'SCADA Server'),
    ('Credential Theft', 'Phishing attack on engineer', 'credential_access', 'T1566', 'Phishing', 'multi', 'medium', 'HMI Station'),
    ('False Data Injection', 'Inject false sensor readings', 'impact', 'T1565', 'Data Manipulation', 'multi', 'critical', 'Sensor Array'),
    ('Network Reconnaissance', 'Port scanning of SCADA network', 'reconnaissance', 'T1046', 'Network Service Discovery', 'single', 'low', 'Entire Network'),
]
scenarios = []
for name, desc, cat, mid, mname, stage, sev, target in scenario_data:
    s, _ = ThreatScenario.objects.get_or_create(name=name, defaults={
        'description': desc, 'attack_category': cat, 'mitre_technique_id': mid,
        'mitre_technique_name': mname, 'stage_type': stage, 'severity': sev,
        'target_component': target, 'status': random.choice(['completed','running','scheduled','draft']),
        'created_by': admin
    })
    scenarios.append(s)

print("Creating Sensor Readings (50 records)...")
for i in range(50):
    ts = timezone.now() - timedelta(hours=random.randint(0, 72))
    is_anomaly = random.random() < 0.15
    SensorReading.objects.create(
        generator=random.choice(dgs) if random.random() > 0.3 else None,
        controller=random.choice(ctrls) if random.random() > 0.5 else None,
        protocol=random.choice(['dnp3', 'modbus', 'iec61850']),
        voltage=round(random.gauss(415, 10 if is_anomaly else 3), 2),
        current=round(random.gauss(100, 15 if is_anomaly else 5), 2),
        frequency=round(random.gauss(50, 0.5 if is_anomaly else 0.1), 3),
        power_kw=round(random.uniform(50, 300), 2),
        reactive_power_kvar=round(random.uniform(0, 50), 2),
        power_factor=round(random.uniform(0.85, 1.0), 3),
        temperature_c=round(random.uniform(20, 65), 1),
        is_anomaly=is_anomaly,
        anomaly_score=round(random.uniform(0.7, 1.0) if is_anomaly else random.uniform(0, 0.3), 4),
    )

print("Creating Device Statuses...")
for name, dtype, ip, status in [
    ('SCADA Server', 'Server', '192.168.1.100', 'online'),
    ('Primary Controller', 'Controller', '192.168.1.10', 'online'),
    ('Backup Controller', 'Controller', '192.168.1.11', 'warning'),
    ('Network Switch 1', 'Switch', '192.168.1.1', 'online'),
    ('HMI Station 1', 'HMI', '192.168.1.50', 'online'),
    ('Solar Inverter 1', 'Inverter', '192.168.2.10', 'offline'),
]:
    DeviceStatus.objects.get_or_create(device_name=name, defaults={
        'device_type': dtype, 'ip_address': ip, 'status': status,
        'uptime_hours': round(random.uniform(0, 8760), 1),
        'cpu_usage': round(random.uniform(5, 85), 1),
        'memory_usage': round(random.uniform(20, 90), 1),
    })

print("Creating IDS Rules...")
for name, rt, rc, thresh in [
    ('DNP3 Replay Detection', 'signature', 'alert dnp3 any any -> any 20000 (msg:"DNP3 Replay"; sid:1001;)', 0.9),
    ('Voltage Anomaly', 'anomaly', 'if voltage > nominal * 1.1 or voltage < nominal * 0.9: alert', 0.85),
    ('Port Scan Detection', 'signature', 'alert tcp any any -> 192.168.1.0/24 any (flags:S; threshold:type both,track by_src,count 20,seconds 1;)', 0.95),
    ('Frequency Deviation', 'anomaly', 'if abs(frequency - 50.0) > 0.5: alert_critical', 0.8),
]:
    IDSRule.objects.get_or_create(name=name, defaults={
        'rule_type': rt, 'rule_content': rc, 'threshold': thresh,
        'is_active': True, 'created_by': admin
    })

print("Creating Anomaly Detection Configs...")
AnomalyDetectionConfig.objects.get_or_create(name='Primary Anomaly Detector', defaults={
    'algorithm': 'isolation_forest', 'contamination': 0.1, 'sensitivity': 0.85, 'is_active': True
})
AnomalyDetectionConfig.objects.get_or_create(name='Secondary Detector', defaults={
    'algorithm': 'one_class_svm', 'contamination': 0.05, 'sensitivity': 0.9, 'is_active': True
})

print("Creating Redundancy Mechanisms...")
for name, mt, primary, backup, rt in [
    ('Controller Failover', 'failover', 'Primary Controller', 'Backup Controller', 5),
    ('SCADA Backup', 'data_replication', 'SCADA Server', 'Backup SCADA', 30),
    ('Power Redundancy', 'backup_power', 'Grid Power', 'Battery Storage 1', 2),
]:
    RedundancyMechanism.objects.get_or_create(name=name, defaults={
        'mechanism_type': mt, 'primary_component': primary,
        'backup_component': backup, 'recovery_time_seconds': rt, 'is_enabled': True
    })

print("Creating Security Alerts...")
for title, desc, sev, sip, tip in [
    ('Critical: DNP3 Replay Detected', 'Multiple replayed DNP3 packets from unknown source', 'critical', '10.0.0.5', '192.168.1.10'),
    ('Warning: Voltage Spike', 'Voltage exceeded safe threshold on Zone A', 'warning', '192.168.2.10', '192.168.1.10'),
    ('Info: Port Scan', 'Port scan detected from external IP', 'info', '203.0.113.45', '192.168.1.100'),
]:
    SecurityAlert.objects.get_or_create(title=title, defaults={
        'description': desc, 'severity': sev, 'source_ip': sip, 'target_ip': tip
    })

print("Creating Analysis Results...")
for name, at, corr, risk in [
    ('Q1 Correlation Analysis', 'correlation', 0.72, 7.2),
    ('Voltage Pattern Study', 'pattern', 0.45, 4.5),
    ('Attack Dependency Map', 'dependency', 0.88, 8.8),
]:
    AnalysisResult.objects.get_or_create(name=name, defaults={
        'analysis_type': at, 'scenario': random.choice(scenarios),
        'summary': f'{name} completed. Significant patterns found.',
        'correlation_score': corr, 'risk_score': risk,
        'attack_pattern': 'Sequential lateral movement detected',
        'recommendations': 'Update IDS rules and increase monitoring frequency.',
    })

print("\n✅ Database populated successfully!")
print("   Admin login: admin / Admin@123")
print("   User login:  testuser / User@123")
print("Creating Attack Events (history data)...")
from threat_scenarios.models import AttackEvent
event_types = ['Port Scan', 'Brute Force', 'Replay Attack', 'MITM', 'DoS Flood', 'Credential Theft', 'False Injection']
for scenario in ThreatScenario.objects.all():
    for i in range(random.randint(2, 6)):
        AttackEvent.objects.create(
            scenario=scenario,
            event_type=random.choice(event_types),
            source_ip=f"10.0.{random.randint(0,255)}.{random.randint(1,254)}",
            target_ip=f"192.168.1.{random.randint(1,50)}",
            payload=f"Sample payload for event {i+1}",
            is_detected=random.random() > 0.4,
            severity=random.choice(['low','medium','high','critical']),
        )