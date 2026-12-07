from django.core.management.base import BaseCommand

from apps.about.models import CoreValue

VALUES = [
    ('Clean Code', 'code', 'I write code that is simple to read, easy to change, and organized so a team can work with it.'),
    ('User First', 'user', 'Every layout and button is designed to be clear, fast and comfortable on any screen size.'),
    ('Always Learning', 'book', 'Technology changes fast, so I keep learning new tools and improving my work with every project.'),
]


class Command(BaseCommand):
    help = 'Add the starter core values (safe to run more than once).'

    def handle(self, *args, **options):
        if CoreValue.objects.exists():
            self.stdout.write('Skipped core values (already has data).')
        else:
            for i, (title, icon, text) in enumerate(VALUES, start=1):
                CoreValue.objects.create(title=title, icon=icon, description=text, order=i)
            self.stdout.write('Added the starter core values.')
        self.stdout.write(self.style.SUCCESS('Done. Edit them in the admin.'))