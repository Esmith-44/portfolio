from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Project, Skill, Experience, Education, ContactMessage


def home(request):
    featured_projects = Project.objects.filter(featured=True)[:3]
    skills = Skill.objects.all()
    context = {
        'featured_projects': featured_projects,
        'skills': skills,
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    experiences = Experience.objects.all()
    education = Education.objects.all()
    skills_by_category = {}
    for skill in Skill.objects.all():
        cat = skill.get_category_display()
        skills_by_category.setdefault(cat, []).append(skill)
    context = {
        'experiences': experiences,
        'education': education,
        'skills_by_category': skills_by_category,
    }
    return render(request, 'portfolio/about.html', context)


def projects(request):
    all_projects = Project.objects.all()
    context = {'projects': all_projects}
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portfolio/project_detail.html', {'project': project})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )
            messages.success(request, "Thanks for reaching out! I'll get back to you soon.")
            return redirect('contact')
        else:
            messages.error(request, 'Please fill in all fields.')
    return render(request, 'portfolio/contact.html')
