from django.contrib import admin

from .models import Profile, SiteSetting, SocialLink, Testimonial

admin.site.site_header = 'Portfolio Admin'
admin.site.site_title = 'Portfolio Admin'
admin.site.index_title = 'Manage your portfolio content'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Main', {'fields': ('full_name', 'role', 'short_intro', 'about_text')}),
        ('Mission and vision (About page)', {'fields': ('mission', 'vision')}),
        ('Photo', {'fields': ('photo',)}),
        ('Details', {'fields': ('email', 'phone', 'address', 'location', 'degree', 'languages', 'interests', 'working_hours', 'availability')}),
        ('Home page text', {'fields': ('extra_roles', 'years_learning', 'about_heading')}),
    )

    def has_add_permission(self, request):
        # Only one profile is allowed
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'url', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Branding', {'fields': ('site_name', 'logo', 'favicon')}),
        ('Search engines and footer', {'fields': ('meta_description', 'footer_text')}),
        ('Home page sections', {
            'description': 'Untick a box to hide that section on the Home page. Nothing is deleted.',
            'fields': ('show_stats', 'show_services', 'show_projects', 'show_tech_stack', 'show_testimonials'),
        }),
        ('Maintenance mode', {'fields': ('maintenance_mode', 'maintenance_message')}),
    )

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# ---------- Dashboard on the admin home page ----------

def dashboard_data():
    # Imported here so this file never causes a circular import
    from apps.contact.models import ContactMessage
    from apps.projects.models import Project
    from apps.resume.models import CVDownloadLog
    from apps.services.models import Service
    from apps.skills.models import Skill

    return {
        'new_messages': ContactMessage.objects.filter(status='new').count(),
        'total_messages': ContactMessage.objects.exclude(status='spam').count(),
        'projects': Project.objects.count(),
        'skills': Skill.objects.count(),
        'services': Service.objects.count(),
        'cv_downloads': CVDownloadLog.objects.count(),
        'latest_messages': ContactMessage.objects.exclude(status='spam')[:5],
    }


_original_index = admin.site.index


def index_with_dashboard(request, extra_context=None):
    context = dict(extra_context or {})
    context['dashboard'] = dashboard_data()
    return _original_index(request, context)


admin.site.index = index_with_dashboard