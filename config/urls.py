from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import TemplateView

from apps.core.sitemaps import sitemaps
from apps.core.views import robots_txt

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path('about/', include('apps.about.urls')),
    path('skills/', include('apps.skills.urls')),
    path('experience/', include('apps.experience.urls')),
    path('services/', include('apps.services.urls')),
    path('projects/', include('apps.projects.urls')),
    path('contact/', include('apps.contact.urls')),
    path('download-cv/', include('apps.resume.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt, name='robots'),
    path('', include('apps.core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += [
        path('preview-404/', TemplateView.as_view(template_name='404.html')),
        path('preview-500/', TemplateView.as_view(template_name='500.html')),
    ]