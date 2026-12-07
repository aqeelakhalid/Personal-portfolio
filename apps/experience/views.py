from django.shortcuts import render

from .models import Experience


def experience(request):
    entries = list(Experience.objects.all())
    return render(request, 'experience/experience.html', {
        'work_entries': [e for e in entries if not e.is_education],
        'education_entries': [e for e in entries if e.is_education],
    })