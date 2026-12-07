from django.shortcuts import render

from .models import FAQ, ProcessStep, Service


def services(request):
    return render(request, 'services/services.html', {
        'services': Service.objects.filter(is_active=True),
        'process_steps': ProcessStep.objects.filter(is_active=True),
        'faqs': FAQ.objects.filter(is_active=True),
    })