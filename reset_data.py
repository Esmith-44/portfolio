"""Reset skills, experience, and education from resume. Run with venv active."""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from portfolio.models import Skill, Experience, Education
import datetime

# ── Skills ────────────────────────────────────────────────────────────────────
Skill.objects.all().delete()

skills = [
    # Networking — core expertise
    ('Routing & Switching (OSPF, IS-IS, SPBM)', 'network', 95, 0),
    ('Wireless Engineering & RF Planning',       'network', 90, 1),
    ('Network Security & 802.1X / NAC',          'network', 92, 2),
    ('VLAN Design & Network Architecture',        'network', 93, 3),
    ('Network Monitoring (Splunk, SNMP, XIQ-SE)', 'network', 88, 4),
    ('Fiber Testing & Splicing / Physical Layer', 'network', 87, 5),
    # Scripting & Programming — honest levels
    ('Python (scripting & automation)',  'language', 60, 6),
    ('SQL',                              'language', 65, 7),
    ('R',                                'language', 50, 8),
    # Frameworks & Learning
    ('Django',     'framework', 55, 9),
    ('LangChain',  'framework', 45, 10),
    # Tools & Platforms
    ('Red Hat Enterprise Linux',        'tool', 82, 11),
    ('Windows Server',                  'tool', 76, 12),
    ('Ekahau (Wi-Fi Site Survey)',      'tool', 88, 13),
    ('VMware ESXi / Virtualization',    'tool', 70, 14),
    ('Wireshark / Packet Analysis',     'tool', 85, 15),
]

for name, cat, prof, order in skills:
    Skill.objects.create(name=name, category=cat, proficiency=prof, order=order)

print(f"Created {len(skills)} skills.")

# ── Experience ─────────────────────────────────────────────────────────────────
Experience.objects.all().delete()

experiences = [
    {
        'title': 'Senior Network Administrator',
        'company': 'Baylor University',
        'location': 'Waco, TX',
        'start_date': datetime.date(2011, 1, 1),
        'end_date': None,
        'description': (
            'Architect and maintain enterprise-scale campus network infrastructure spanning academic, '
            'administrative, research, residential, and public-facing environments. Lead network engineer '
            'for McLane Stadium (45,000-seat), Ferrell Center (10,000-seat), and Foster Pavilion (7,500-seat). '
            'Designed and deployed 802.1X wired NAC architecture and secure wireless guest networks. '
            'Developed Python scripts to automate network configuration and device provisioning. '
            'Migrated DXNetOps Spectrum to a three-node distributed RHEL cluster. '
            'Hire, train, and mentor student technicians.'
        ),
        'order': 0,
    },
    {
        'title': 'Communications Technician',
        'company': 'Baylor University',
        'location': 'Waco, TX',
        'start_date': datetime.date(2009, 1, 1),
        'end_date': datetime.date(2011, 1, 1),
        'description': (
            'Troubleshot network issues across campus infrastructure; led infrastructure projects '
            'coordinating timelines, vendor resources, and stakeholder communication. '
            'Supervised student technicians and ensured service quality across network operations.'
        ),
        'order': 1,
    },
    {
        'title': 'Broadband Network Technician (Senior)',
        'company': 'Grande Communications',
        'location': 'Waco, TX',
        'start_date': datetime.date(2004, 1, 1),
        'end_date': datetime.date(2009, 1, 1),
        'description': (
            'Maintained and constructed HFC broadband networks including optical nodes, amplifiers, '
            'power supplies, and fiber. Balanced nodes, resolved escalated service issues, trained '
            'technicians across multiple markets, and conducted FCC compliance testing.'
        ),
        'order': 2,
    },
    {
        'title': 'PMEL Technician',
        'company': 'United States Air Force',
        'location': '',
        'start_date': datetime.date(1998, 1, 1),
        'end_date': datetime.date(2002, 1, 1),
        'description': (
            'Repaired, calibrated, and maintained precision test and diagnostic equipment across '
            'electrical, RF, microwave, and mechanical domains. Developed disciplined troubleshooting '
            'methodology under military standards.'
        ),
        'order': 3,
    },
]

for exp in experiences:
    Experience.objects.create(**exp)

print(f"Created {len(experiences)} experience entries.")

# ── Education ──────────────────────────────────────────────────────────────────
Education.objects.all().delete()

education = [
    {
        'institution': 'Baylor University',
        'degree': 'Master of Science, Information Systems',
        'field': 'Data Analytics Concentration',
        'start_year': 2024,
        'end_year': None,
        'description': 'Expected Dec 2026. Coursework includes AI Principles, Machine Learning, Data Analytics, Database Management, and Enterprise Systems.',
        'order': 0,
    },
    {
        'institution': 'Angelo State University',
        'degree': 'Bachelor of Science, Intelligence and Analysis',
        'field': 'Magna Cum Laude',
        'start_year': 2018,
        'end_year': 2021,
        'description': '',
        'order': 1,
    },
    {
        'institution': 'Community College of the Air Force (CCAF)',
        'degree': 'AAS, Electronics Systems Technology',
        'field': '',
        'start_year': 1998,
        'end_year': 2001,
        'description': '',
        'order': 2,
    },
]

for edu in education:
    Education.objects.create(**edu)

print(f"Created {len(education)} education entries.")
print("\nAll data reset successfully!")
