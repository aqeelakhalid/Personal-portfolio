from django.db import models


class Service(models.Model):
    ICON_CHOICES = [
        ('responsive', 'Responsive (monitor)'),
        ('code', 'Code'),
        ('database', 'Database'),
        ('redesign', 'Redesign (gear)'),
        ('seo', 'SEO (magnifier)'),
        ('maintenance', 'Maintenance (wrench)'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=80)
    description = models.TextField()
    benefits = models.TextField(blank=True, help_text='Key benefits of this service. One per line.')
    icon = models.CharField(max_length=20, choices=ICON_CHOICES, default='code')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    @property
    def benefit_list(self):
        return [line.strip() for line in self.benefits.splitlines() if line.strip()]


class ProcessStep(models.Model):
    """One step of 'How I work' on the Services page."""

    title = models.CharField(max_length=60)
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'process step'
        verbose_name_plural = 'process steps'

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question