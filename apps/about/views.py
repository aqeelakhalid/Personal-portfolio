from django.shortcuts import render

from apps.skills.models import Skill

from .models import Certification, CoreValue


def about(request):
    tech_names = list(dict.fromkeys(
        Skill.objects.filter(is_active=True).values_list('name', flat=True)
    ))
    return render(request, 'about/about.html', {
        'certifications': Certification.objects.all(),
        'values': CoreValue.objects.filter(is_active=True),
        'tech_names': tech_names,
    })