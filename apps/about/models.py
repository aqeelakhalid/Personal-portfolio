from django.db import models


class Certification(models.Model):
    title = models.CharField(max_length=120)
    issuer = models.CharField(max_length=120, help_text='Platform or institute that gave the certificate.')
    year = models.CharField(max_length=10, blank=True)
    credential_url = models.URLField(blank=True, help_text='Optional link where the certificate can be verified.')
    image = models.ImageField(upload_to='certificates/', blank=True, help_text='Optional picture of the certificate.')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class CoreValue(models.Model):
    """Shown in 'What I value as a developer' on the About page."""

    ICON_CHOICES = [
        ('code', 'Code'),
        ('user', 'People'),
        ('book', 'Learning'),
        ('star', 'Quality'),
        ('shield', 'Honesty and trust'),
        ('heart', 'Care'),
    ]

    title = models.CharField(max_length=60)
    description = models.TextField()
    icon = models.CharField(max_length=20, choices=ICON_CHOICES, default='star')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'core value'
        verbose_name_plural = 'core values'

    def __str__(self):
        return self.title