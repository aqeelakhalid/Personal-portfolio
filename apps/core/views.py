from django.core.paginator import Paginator
from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import render

from apps.about.models import Certification, CoreValue
from apps.contact.forms import ContactForm
from apps.contact.views import requested_subject
from apps.experience.models import Experience
from apps.projects.models import Project, ProjectCategory
from apps.services.models import FAQ, ProcessStep, Service
from apps.skills.models import LearningItem, Skill, SkillCategory

from .models import Testimonial

PROJECTS_PER_PAGE = 6


def home(request):
    """The one-page portfolio: every section is filled from the database."""
    projects = Project.objects.filter(is_active=True)
    active_skills = Skill.objects.filter(is_active=True)

    skill_categories = [
        category for category in SkillCategory.objects.prefetch_related(
            Prefetch('skills', queryset=active_skills, to_attr='active_skills')
        )
        if category.active_skills
    ]
    tech_names = list(dict.fromkeys(active_skills.values_list('name', flat=True)))

    entries = list(Experience.objects.all())
    page_obj = Paginator(projects.select_related('project_category'), PROJECTS_PER_PAGE).get_page(1)

    context = {
        # About
        'certifications': Certification.objects.all(),
        'values': CoreValue.objects.filter(is_active=True),
        # Skills
        'skill_categories': skill_categories,
        'learning_items': LearningItem.objects.all(),
        'tech_names': tech_names,
        # Services
        'services': Service.objects.filter(is_active=True),
        'process_steps': ProcessStep.objects.filter(is_active=True),
        'faqs': FAQ.objects.filter(is_active=True),
        # Projects
        'categories': list(ProjectCategory.objects.filter(projects__is_active=True).distinct()),
        'selected': '',
        'page_obj': page_obj,
        # Experience
        'work_entries': [e for e in entries if not e.is_education],
        'education_entries': [e for e in entries if e.is_education],
        # Contact
        'form': ContactForm(initial={'subject': requested_subject(request)}),
        # Home only
        'testimonials': Testimonial.objects.filter(is_active=True),
        'stats': {
            'projects': projects.count(),
            'technologies': len(tech_names),
            'certifications': Certification.objects.count(),
        },
    }
    return render(request, 'core/home.html', context)


def robots_txt(request):
    lines = [
        'User-agent: *',
        'Disallow: /admin/',
        'Disallow: /download-cv/',
        '',
        f'Sitemap: {request.build_absolute_uri("/sitemap.xml")}',
    ]
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain')