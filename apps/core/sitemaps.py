from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.projects.models import Project


class StaticPagesSitemap(Sitemap):
    changefreq = 'monthly'
    protocol = 'http' if settings.DEBUG else 'https'

    def items(self):
        return [
            'core:home', 'about:about', 'skills:skills', 'experience:experience',
            'services:services', 'projects:projects', 'contact:contact',
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return 1.0 if item == 'core:home' else 0.8


class ProjectSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6
    protocol = 'http' if settings.DEBUG else 'https'

    def items(self):
        return Project.objects.filter(is_active=True)


sitemaps = {
    'pages': StaticPagesSitemap,
    'projects': ProjectSitemap,
}