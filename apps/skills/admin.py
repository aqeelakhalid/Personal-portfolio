from django.contrib import admin

from .models import LearningItem, Skill, SkillCategory


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'order')
    list_editable = ('order',)
    inlines = [SkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'icon', 'level', 'order', 'is_active')
    list_editable = ('icon', 'level', 'order', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name',)


@admin.register(LearningItem)
class LearningItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)