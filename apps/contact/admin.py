import csv

from django.contrib import admin
from django.http import HttpResponse

from .models import ContactMessage


def safe_cell(value):
    """Stop spreadsheet programs from running text that starts with = + - @ as a formula."""
    text = '' if value is None else str(value)
    return "'" + text if text[:1] in ('=', '+', '-', '@') else text


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'status', 'received_at')
    list_filter = ('status', 'received_at')
    search_fields = ('name', 'email', 'subject', 'message')
    date_hierarchy = 'received_at'
    readonly_fields = (
        'name', 'email', 'phone', 'subject', 'message',
        'received_at', 'ip_address', 'email_error', 'replied_at',
    )
    fieldsets = (
        ('Message', {'fields': ('name', 'email', 'phone', 'subject', 'message', 'received_at', 'ip_address')}),
        ('Status', {'fields': ('status', 'email_error')}),
        ('Reply', {'fields': ('reply_text', 'replied_at')}),
    )
    actions = ['mark_read', 'mark_archived', 'mark_spam', 'export_csv']

    def has_add_permission(self, request):
        return False

    def change_view(self, request, object_id, form_url='', extra_context=None):
        # Opening a new message marks it as read
        if request.method == 'GET':
            ContactMessage.objects.filter(pk=object_id, status='new').update(status='read')
        return super().change_view(request, object_id, form_url, extra_context)

    @admin.action(description='Mark selected messages as read')
    def mark_read(self, request, queryset):
        self.message_user(request, f'{queryset.update(status="read")} message(s) marked as read.')

    @admin.action(description='Archive selected messages')
    def mark_archived(self, request, queryset):
        self.message_user(request, f'{queryset.update(status="archived")} message(s) archived.')

    @admin.action(description='Mark selected messages as spam')
    def mark_spam(self, request, queryset):
        self.message_user(request, f'{queryset.update(status="spam")} message(s) marked as spam.')

    @admin.action(description='Export selected messages to CSV')
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="contact_messages.csv"'
        writer = csv.writer(response)
        writer.writerow(['Received', 'Name', 'Email', 'Phone', 'Subject', 'Message', 'Status', 'IP address'])
        for m in queryset:
            writer.writerow([
                m.received_at.strftime('%Y-%m-%d %H:%M'),
                safe_cell(m.name), safe_cell(m.email), safe_cell(m.phone),
                safe_cell(m.subject), safe_cell(m.message),
                m.get_status_display(), m.ip_address or '',
            ])
        return response