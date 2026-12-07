from django.db.models import Prefetch
from django.shortcuts import render

from .models import LearningItem, Skill, SkillCategory


def skills(request):
    categories = SkillCategory.objects.prefetch_related(
        Prefetch('skills', queryset=Skill.objects.filter(is_active=True), to_attr='active_skills')
    )
    # Hide categories that have no visible skills
    categories = [category for category in categories if category.active_skills]

    return render(request, 'skills/skills.html', {
        'categories': categories,
        'learning_items': LearningItem.objects.all(),
    })