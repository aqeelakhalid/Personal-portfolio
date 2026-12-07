from django.contrib import admin

from .models import CVDownloadLog, CVFile


@admin.register(CVFile)
class CVFileAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'uploaded_at', 'download_count', 'last_downloaded')
    list_editable = ('is_active',)
    fields = ('title', 'file', 'is_active', 'uploaded_at', 'download_count', 'last_downloaded')
    readonly_fields = ('uploaded_at', 'download_count', 'last_downloaded')


@admin.register(CVDownloadLog)
class CVDownloadLogAdmin(admin.ModelAdmin):
    list_display = ('cv', 'downloaded_at', 'source_page', 'ip_address')
    list_filter = ('source_page', 'cv')
    date_hierarchy = 'downloaded_at'

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False