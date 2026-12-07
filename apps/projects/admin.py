from django import forms
from django.contrib import admin
from django.db import models

from .models import Project, ProjectCategory, ProjectImage


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'project_category', 'technologies', 'has_github', 'has_live', 'is_featured', 'is_active', 'order')
    list_editable = ('is_featured', 'is_active', 'order')
    list_filter = ('project_category', 'is_active', 'is_featured')
    search_fields = ('title', 'technologies')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectImageInline]
    formfield_overrides = {
        models.TextField: {'widget': forms.Textarea(attrs={'rows': 4, 'cols': 90})},
    }
    fieldsets = (
        ('Project card', {'fields': ('title', 'slug', 'project_category', 'category', 'summary', 'thumbnail', 'color', 'technologies', 'order', 'is_active', 'is_featured')}),
        ('Links (real links only)', {'fields': ('github_url', 'live_url')}),
        ('Details page', {
            'description': 'Sections you leave empty are hidden on the details page. Write one point per line in the list fields. Add extra screenshots in the Gallery images table at the bottom.',
            'fields': ('completion_date', 'duration', 'year', 'overview', 'problem', 'objectives', 'features', 'role', 'challenges', 'solutions', 'results', 'learned'),
        }),
    )

    @admin.display(boolean=True, description='GitHub')
    def has_github(self, obj):
        return bool(obj.github_url)

    @admin.display(boolean=True, description='Live demo')
    def has_live(self, obj):
        return bool(obj.live_url)