from django.core.management.base import BaseCommand

from apps.services.models import FAQ, ProcessStep, Service

BENEFITS = {
    'Responsive Websites': 'Looks good on phones, tablets and desktops\nFast loading pages\nClean, easy to maintain code',
    'Django Web Apps': 'A real database behind your site\nSecure login and forms\nRoom to grow with new features',
    'Admin Panels': 'Update content without touching code\nSimple, clear forms\nControl what is visible on the site',
    'Redesign & Fixes': 'Fresh, modern look\nBetter speed and layout\nFewer bugs and broken pages',
    'SEO Basics': 'Clear page titles and descriptions\nClean structure for search engines\nReadable page addresses',
    'Maintenance': 'Regular small updates\nQuick fixes when something breaks\nPeace of mind after launch',
}

STEPS = [
    ('Discuss', 'We talk about your goals, your audience and what you need.'),
    ('Design', 'I plan the layout and the look, and share it for your feedback.'),
    ('Build', 'I write clean code and test it on different screen sizes.'),
    ('Launch', 'The website goes live, and I stay available for support.'),
]

FAQS = [
    ('How long does a project take?',
     'It depends on the size of the project. After we talk about what you need, I give you an honest time estimate before starting.'),
    ('What do I need to get started?',
     'A short description of your idea, any content you already have (text, images, a logo) and examples of websites you like.'),
    ('Can I update the website myself later?',
     'Yes. The websites I build include an admin panel, so you can change text, images and projects without writing code.'),
    ('How will we communicate?',
     'Through the contact form or email. I reply as soon as I can, usually within two to three days.'),
]


class Command(BaseCommand):
    help = 'Add sample benefits, process steps and FAQs (safe to run more than once).'

    def handle(self, *args, **options):
        updated = 0
        for title, text in BENEFITS.items():
            updated += Service.objects.filter(title=title, benefits='').update(benefits=text)
        self.stdout.write(f'Added benefits to {updated} service(s).')

        if ProcessStep.objects.exists():
            self.stdout.write('Skipped process steps (already has data).')
        else:
            for i, (title, text) in enumerate(STEPS, start=1):
                ProcessStep.objects.create(title=title, description=text, order=i)
            self.stdout.write('Added sample process steps.')

        if FAQ.objects.exists():
            self.stdout.write('Skipped FAQs (already has data).')
        else:
            for i, (question, answer) in enumerate(FAQS, start=1):
                FAQ.objects.create(question=question, answer=answer, order=i)
            self.stdout.write('Added sample FAQs.')

        self.stdout.write(self.style.SUCCESS('Done. Edit everything in the admin.'))