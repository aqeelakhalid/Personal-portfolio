from django.db import models


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('archived', 'Archived'),
        ('spam', 'Spam'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new', db_index=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    received_at = models.DateTimeField(auto_now_add=True)
    reply_text = models.TextField(
        blank=True,
        help_text='Write a reply here and save. It is emailed to the visitor and kept with the message.',
    )
    replied_at = models.DateTimeField(null=True, blank=True, editable=False)
    email_error = models.CharField(max_length=300, blank=True, editable=False)

    class Meta:
        ordering = ['-received_at']
        verbose_name = 'contact message'
        verbose_name_plural = 'contact messages'

    def __str__(self):
        return f'{self.name}: {self.subject}'