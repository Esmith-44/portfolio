"""Run with: python seed_data.py  (from the Portfolio directory with venv active)"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from portfolio.models import Skill, Project, Experience, Education

# Skills
skills = [
    ('Python', 'language', 92, 'fa-python'),
    ('JavaScript', 'language', 70, 'fa-js'),
    ('SQL', 'language', 80, ''),
    ('Django', 'framework', 85, ''),
    ('LangChain', 'ai_ml', 78, ''),
    ('Scikit-learn', 'ai_ml', 75, ''),
    ('Machine Learning', 'ai_ml', 78, ''),
    ('NLP / LLMs', 'ai_ml', 72, ''),
    ('Git & GitHub', 'tool', 88, 'fa-github'),
    ('Docker', 'tool', 60, 'fa-docker'),
    ('REST APIs', 'tool', 82, ''),
    ('Data Analysis', 'tool', 80, ''),
]
for i, (name, cat, prof, icon) in enumerate(skills):
    Skill.objects.get_or_create(name=name, defaults={'category': cat, 'proficiency': prof, 'icon_class': icon, 'order': i})

# Projects
projects_data = [
    {
        'title': 'AI Handyman Assistant',
        'slug': 'ai-handyman-assistant',
        'short_description': 'LangChain-powered chatbot that helps homeowners troubleshoot repairs and find local contractors.',
        'description': 'Built a full-stack AI assistant using Django and LangChain that answers home-repair questions with contextual memory. The assistant uses a RAG (Retrieval-Augmented Generation) pipeline over a curated knowledge base of repair guides.\n\nKey features include multi-turn conversation with memory, tool-use for contractor lookup, and a clean Django front-end. Deployed locally with SQLite-backed conversation history.',
        'tech_stack': 'Python, Django, LangChain, OpenAI API, SQLite',
        'featured': True,
        'order': 0,
    },
    {
        'title': 'Campus Skill Swap',
        'slug': 'campus-skill-swap',
        'short_description': 'Peer-to-peer skill exchange platform for Baylor University students to trade tutoring and services.',
        'description': 'A Django web application that lets students post skills they can teach and skills they want to learn, then match with peers for skill exchanges.\n\nFeatures include user authentication, profile management, a matching algorithm, in-app messaging, and an admin dashboard. Built as a full-stack project using Django, SQLite, and vanilla JavaScript.',
        'tech_stack': 'Python, Django, JavaScript, SQLite, Bootstrap',
        'featured': True,
        'order': 1,
    },
    {
        'title': 'Learning Log',
        'slug': 'learning-log',
        'short_description': 'Personal learning journal web app for tracking topics, notes, and progress over time.',
        'description': 'A Django-based journaling app that lets users create topics and add entries tracking their learning journey. Built following best practices for Django development including user authentication, CRUD operations, and deployment configuration.\n\nThis project reinforced core Django concepts: models, views, templates, forms, and the admin interface.',
        'tech_stack': 'Python, Django, SQLite, Bootstrap',
        'featured': True,
        'order': 2,
    },
    {
        'title': 'ML Experiments Notebook',
        'slug': 'ml-experiments-notebook',
        'short_description': 'Collection of machine learning experiments covering classification, regression, and clustering.',
        'description': 'A curated set of Jupyter notebooks exploring classic ML algorithms using scikit-learn and real-world datasets. Topics include linear regression, decision trees, k-means clustering, and model evaluation techniques.\n\nEach notebook includes exploratory data analysis, feature engineering, model training, and performance visualization.',
        'tech_stack': 'Python, Scikit-learn, Pandas, Matplotlib, Jupyter',
        'featured': False,
        'order': 3,
    },
]
for p in projects_data:
    Project.objects.get_or_create(slug=p['slug'], defaults=p)

# Education
Education.objects.get_or_create(
    institution='Baylor University',
    defaults={
        'degree': 'Master of Science in Information Systems',
        'field': 'Artificial Intelligence',
        'start_year': 2024,
        'end_year': None,
        'description': 'Concentration in AI. Coursework: AI Principles, Machine Learning, Data Analytics, Enterprise Systems, and Database Management.',
        'order': 0,
    }
)

print("Seed data loaded successfully!")
