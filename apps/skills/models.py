from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class SkillCategory(models.Model):
    ICON_CHOICES = [
        ('frontend', 'Frontend (monitor)'),
        ('backend', 'Backend (database)'),
        ('tools', 'Tools (wrench)'),
        ('other', 'Other (code)'),
    ]

    name = models.CharField(max_length=60)
    icon = models.CharField(max_length=20, choices=ICON_CHOICES, default='other')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'skill categories'

    def __str__(self):
        return self.name


class Skill(models.Model):
    ICON_CHOICES = [
        ('layout', 'Layout / HTML (page layout)'),
        ('style', 'Styling / CSS (drop)'),
        ('code', 'Code / JavaScript (brackets)'),
        ('terminal', 'Terminal / Python (command line)'),
        ('server', 'Server / Django (server)'),
        ('database', 'Database / SQL (database)'),
        ('git', 'Git and GitHub (branch)'),
        ('tools', 'Tools (wrench)'),
        ('responsive', 'Responsive design (monitor)'),
        ('globe', 'Web (globe)'),
        ('other', 'Other (star)'),
    ]

    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=60)
    icon = models.CharField(
        max_length=20, choices=ICON_CHOICES, default='other',
        help_text='Small icon shown next to the skill name.',
    )
    level = models.PositiveSmallIntegerField(
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text='A number from 0 to 100.',
    )
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True, help_text='Untick to hide this skill without deleting it.')

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f'{self.name} ({self.level}%)'


class LearningItem(models.Model):
    """Shown in the 'Currently learning' section."""

    name = models.CharField(max_length=60)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name