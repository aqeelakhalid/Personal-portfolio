from django.db import models


class Profile(models.Model):
    """Your personal details. Only one Profile can exist."""

    full_name = models.CharField(max_length=100, default='Aqeela Khalid')
    role = models.CharField(max_length=100, default='Full-Stack Web Developer')
    short_intro = models.TextField(
        help_text='Short text shown in the Home page hero section.',
        default='I am a BSCS student who builds clean, fast and responsive websites with Django, HTML, CSS and JavaScript.',
    )
    about_text = models.TextField(
        blank=True,
        help_text='Longer story for the About page. Leave a blank line between paragraphs.',
    )
    mission = models.TextField(blank=True, help_text='Your mission, in one or two sentences (About page). Leave empty to hide it.')
    vision = models.TextField(blank=True, help_text='Your vision, in one or two sentences (About page). Leave empty to hide it.')
    photo = models.ImageField(upload_to='profile/', blank=True)
    cv_file = models.FileField(upload_to='cv/', blank=True, verbose_name='CV (PDF)')

    email = models.EmailField(default='aqeela@example.com')
    phone = models.CharField(max_length=30, blank=True)
    address = models.CharField(
        max_length=200, blank=True,
        help_text='Street address or area, shown on the Contact page. Leave empty to show only the city.',
    )
    location = models.CharField(max_length=100, default='Faisalabad, Pakistan')
    degree = models.CharField(max_length=100, default='BSCS, 5th Semester')
    languages = models.CharField(max_length=120, blank=True, help_text='For example: Urdu, English')
    interests = models.CharField(max_length=200, blank=True, help_text='Optional. Separate with commas, for example: Reading, Design, Chess')
    working_hours = models.CharField(
        max_length=120, blank=True,
        help_text='For example: Mon to Sat, 10 am to 6 pm',
    )
    availability = models.CharField(
        max_length=120, default='Internships & freelance',
        help_text='Shown in the green badge and on the About and Contact pages.',
    )

    # ----- Home page text -----
    extra_roles = models.CharField(
        max_length=200, blank=True,
        default='Django Developer, BSCS Student, Problem Solver',
        help_text='Extra titles for the typing effect in the Home hero, shown after your main role. Separate with commas.',
    )
    years_learning = models.PositiveSmallIntegerField(
        default=2,
        help_text='The number shown in the "Years Learning" box on the Home page.',
    )
    about_heading = models.CharField(
        max_length=120, default='Turning ideas into clean, working websites',
        help_text='Heading of the About section on the Home page.',
    )

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        # Always use row 1, so there is never more than one profile
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        """Return the profile, creating it with defaults if it does not exist yet."""
        profile, _ = cls.objects.get_or_create(pk=1)
        return profile

    @property
    def interest_list(self):
        return [item.strip() for item in self.interests.split(',') if item.strip()]

    @property
    def typing_words(self):
        """Main role first, then the extra titles, joined with | for the typing effect."""
        words = [self.role] + [word.strip() for word in self.extra_roles.split(',')]
        return '|'.join(word.replace('|', ' ') for word in words if word.strip())


class SocialLink(models.Model):
    ICON_CHOICES = [
        ('github', 'GitHub'),
        ('linkedin', 'LinkedIn'),
        ('email', 'Email'),
        ('twitter', 'Twitter / X'),
        ('instagram', 'Instagram'),
        ('facebook', 'Facebook'),
        ('youtube', 'YouTube'),
        ('whatsapp', 'WhatsApp'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=50)
    url = models.CharField(max_length=300, help_text='Full link, for example https://github.com/yourname or mailto:you@example.com')
    icon = models.CharField(max_length=20, choices=ICON_CHOICES, default='other')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    name = models.CharField(max_length=80, help_text='Name of the person who gave the feedback.')
    role = models.CharField(max_length=120, blank=True, help_text='For example: Teacher, University or Client, Company')
    quote = models.TextField(help_text='Their feedback, in their own words.')
    order = models.PositiveSmallIntegerField(default=0, help_text='Smaller numbers appear first.')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    @property
    def initials(self):
        letters = ''.join(word[0] for word in self.name.split()[:2])
        return letters.upper() or '?'


class SiteSetting(models.Model):
    """Website-wide settings. Only one row exists."""

    site_name = models.CharField(
        max_length=60, default='Portfolio',
        help_text='Shown next to the logo in the navbar and the footer.',
    )
    logo = models.ImageField(
        upload_to='site/', blank=True,
        help_text='Optional square image (at least 100 x 100). If empty, the </> icon is used.',
    )
    favicon = models.ImageField(
        upload_to='site/', blank=True,
        help_text='Optional small icon for the browser tab (PNG or ICO). If empty, the default icon is used.',
    )
    meta_description = models.CharField(
        max_length=160, blank=True,
        help_text='Default description for search engines. Keep it under 160 characters.',
    )
    footer_text = models.CharField(
        max_length=200, blank=True,
        help_text='Line shown at the bottom right of the footer. If empty, "Built with Django, HTML, CSS and JavaScript." is shown.',
    )
    maintenance_mode = models.BooleanField(
        default=False,
        help_text='When ticked, visitors see a "back soon" page. You can still use the admin and see the site while logged in.',
    )
    maintenance_message = models.CharField(
        max_length=200, blank=True,
        help_text='Message shown to visitors during maintenance.',
    )

    # ----- Show or hide Home page sections -----
    show_stats = models.BooleanField(default=True, help_text='The strip with numbers (projects, technologies...).')
    show_services = models.BooleanField(default=True, help_text='The "What I Do" section.')
    show_projects = models.BooleanField(default=True, help_text='The "Featured projects" section.')
    show_tech_stack = models.BooleanField(default=True, help_text='The "Tech Stack" section.')
    show_testimonials = models.BooleanField(default=True, help_text='The testimonials slider (it is also hidden while there are no testimonials).')

    class Meta:
        verbose_name = 'Site settings'
        verbose_name_plural = 'Site settings'

    def __str__(self):
        return 'Site settings'

    def save(self, *args, **kwargs):
        # Always use row 1, so there is never more than one
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        settings_row, _ = cls.objects.get_or_create(pk=1)
        return settings_row