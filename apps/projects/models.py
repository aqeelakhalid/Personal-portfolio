from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

GITHUB_VALIDATOR = RegexValidator(
    regex=r'^https://github\.com/[\w.-]+/[\w.-]+/?$',
    message='Enter the full link to the repository, for example https://github.com/yourname/project-name',
)


def split_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def unique_slug(model, base, pk):
    slug, number = base, 2
    while model.objects.filter(slug=slug).exclude(pk=pk).exists():
        slug = f'{base}-{number}'
        number += 1
    return slug


class ProjectCategory(models.Model):
    """For example: Web, Mobile, Design. Used for the filter buttons on the Projects page."""

    name = models.CharField(max_length=60)
    slug = models.SlugField(max_length=70, unique=True, blank=True)
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'project category'
        verbose_name_plural = 'project categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(ProjectCategory, slugify(self.name) or 'category', self.pk)
        super().save(*args, **kwargs)


class Project(models.Model):
    COLOR_CHOICES = [
        ('blue', 'Blue'),
        ('purple', 'Purple'),
        ('teal', 'Teal'),
    ]

    # ----- Card (list page and Home page) -----
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, null=True, blank=True,
                            help_text='Used in the page address. Filled in automatically from the title.')
    project_category = models.ForeignKey(
        ProjectCategory, null=True, blank=True, on_delete=models.PROTECT,
        related_name='projects', verbose_name='Category',
        help_text='Used for the filter buttons, for example Web, Mobile or Design.',
    )
    category = models.CharField(max_length=60, blank=True, verbose_name='Label above the title',
                                help_text='Optional small label, for example: Full Stack Application. If empty, the category name is shown.')
    summary = models.TextField(help_text='One or two sentences shown on the project card.')
    thumbnail = models.ImageField(upload_to='projects/', blank=True,
                                  help_text='Cover image or screenshot. A wide image (about 1600 x 900) works best. If empty, a colored box is shown.')
    color = models.CharField(max_length=10, choices=COLOR_CHOICES, default='blue',
                             help_text='Color of the box shown when there is no cover image.')
    technologies = models.CharField(max_length=200,
                                    help_text='Separate with commas, for example: Django, HTML, CSS, JavaScript')
    is_featured = models.BooleanField(default=False, help_text='Show on the Home page.')
    is_active = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')

    # ----- Links -----
    github_url = models.URLField(blank=True, validators=[GITHUB_VALIDATOR], verbose_name='GitHub repository',
                                 help_text='The real link to this project\'s repository. Leave empty if it is private.')
    live_url = models.URLField(blank=True, verbose_name='Live demo link',
                               help_text='The real link to the deployed website. Leave empty if there is none.')

    # ----- Detail page -----
    completion_date = models.DateField(null=True, blank=True, help_text='When the project was finished (optional).')
    duration = models.CharField(max_length=60, blank=True, help_text='For example: 3 weeks')
    year = models.CharField(max_length=10, blank=True, help_text='For example: 2026')
    overview = models.TextField(blank=True, help_text='What the project is, in a short paragraph.')
    problem = models.TextField(blank=True, help_text='The problem this project solves.')
    objectives = models.TextField(blank=True, help_text='One objective per line.')
    features = models.TextField(blank=True, help_text='One key feature per line.')
    role = models.TextField(blank=True, help_text='My role and contributions. One point per line.')
    challenges = models.TextField(blank=True, help_text='Challenges I faced. One per line.')
    solutions = models.TextField(blank=True, help_text='How I solved them. One per line.')
    results = models.TextField(blank=True, help_text='Results or outcomes. One per line.')
    learned = models.TextField(blank=True, help_text='What I learned. One point per line.')

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(Project, slugify(self.title) or 'project', self.pk)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('projects:detail', args=[self.slug])

    @property
    def display_category(self):
        """Small label above the title on cards."""
        if self.category:
            return self.category
        return self.project_category.name if self.project_category else ''

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(',') if t.strip()]

    @property
    def filter_tags(self):
        """Lowercase words used by the filter buttons on the Projects page."""
        return ' '.join(t.lower().replace(' ', '-') for t in self.tech_list)

    @property
    def objective_list(self):
        return split_lines(self.objectives)

    @property
    def feature_list(self):
        return split_lines(self.features)

    @property
    def role_list(self):
        return split_lines(self.role)

    @property
    def challenge_list(self):
        return split_lines(self.challenges)

    @property
    def solution_list(self):
        return split_lines(self.solutions)

    @property
    def result_list(self):
        return split_lines(self.results)

    @property
    def learned_list(self):
        return split_lines(self.learned)


class ProjectImage(models.Model):
    """Extra screenshots shown in the gallery on the project's detail page."""

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=150, blank=True)
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'gallery image'
        verbose_name_plural = 'gallery images'

    def __str__(self):
        return self.caption or f'Image {self.pk} of {self.project}'