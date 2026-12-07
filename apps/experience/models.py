from django.core.exceptions import ValidationError
from django.db import models


class Experience(models.Model):
    KIND_CHOICES = [
        ('work', 'Job or freelance work'),
        ('internship', 'Internship'),
        ('volunteer', 'Volunteer work'),
        ('training', 'Training or course'),
        ('education', 'Education (degree, school)'),
    ]

    kind = models.CharField(max_length=12, choices=KIND_CHOICES, default='work')
    title = models.CharField(max_length=100, help_text='Job title or degree, for example: Web Development Intern')
    organization = models.CharField(max_length=120, help_text='Company, institute or university.')
    location = models.CharField(max_length=100, blank=True, help_text='For example: Faisalabad, Pakistan')

    start_date = models.DateField(null=True, blank=True, help_text='When it started. Any day of that month is fine.')
    end_date = models.DateField(null=True, blank=True, help_text='When it ended. Leave empty if you are still there.')
    is_current = models.BooleanField(default=False, help_text='Tick if you currently work or study here. It then shows "Present".')
    period = models.CharField(
        max_length=40, blank=True,
        help_text='Only used if you do not enter dates. For example: 2025 - Present',
    )

    grade = models.CharField(max_length=60, blank=True, help_text='For education: grade, CGPA or result (optional).')
    technologies = models.CharField(max_length=200, blank=True, help_text='Technologies used. Separate with commas, for example: Django, HTML, CSS')
    description = models.TextField(blank=True, help_text='Responsibilities and achievements. One point per line.')
    order = models.PositiveSmallIntegerField(default=0, help_text='Used when dates are missing or equal. Smaller numbers appear first.')

    class Meta:
        ordering = ['-is_current', '-start_date', 'order', '-id']
        verbose_name = 'experience entry'
        verbose_name_plural = 'experience and education'

    def __str__(self):
        return f'{self.title} - {self.organization}'

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({'end_date': 'The end date cannot be before the start date.'})

    @property
    def is_education(self):
        return self.kind == 'education'

    @property
    def period_display(self):
        if self.start_date:
            start = self.start_date.strftime('%b %Y')
            if self.is_current:
                return f'{start} - Present'
            if self.end_date:
                return f'{start} - {self.end_date.strftime("%b %Y")}'
            return start
        return self.period

    @property
    def points(self):
        return [line.strip() for line in self.description.splitlines() if line.strip()]

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(',') if t.strip()]