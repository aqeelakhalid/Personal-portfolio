from django.contrib import admin

from .models import Experience


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'kind', 'when', 'is_current', 'order')
    list_editable = ('order',)
    list_filter = ('kind', 'is_current')
    search_fields = ('title', 'organization')
    fieldsets = (
        ('What', {'fields': ('kind', 'title', 'organization', 'location')}),
        ('When', {'fields': ('start_date', 'end_date', 'is_current', 'period')}),
        ('Details', {'fields': ('grade', 'technologies', 'description', 'order')}),
    )

    @admin.display(description='When')
    def when(self, obj):
        return obj.period_display