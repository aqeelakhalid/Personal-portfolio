from django.core.management.base import BaseCommand

from apps.about.models import Certification
from apps.experience.models import Experience
from apps.projects.models import Project
from apps.services.models import Service
from apps.skills.models import LearningItem, Skill, SkillCategory


class Command(BaseCommand):
    help = 'Fill empty tables with the sample content (safe to run more than once).'

    def handle(self, *args, **options):
        self.seed_skills()
        self.seed_services()
        self.seed_projects()
        self.seed_experience()
        self.seed_certifications()
        self.stdout.write(self.style.SUCCESS('Done. Open the admin to edit the content.'))

    def report(self, name, created):
        if created:
            self.stdout.write(f'Added sample {name}.')
        else:
            self.stdout.write(f'Skipped {name} (already has data).')

    def seed_skills(self):
        if SkillCategory.objects.exists():
            return self.report('skills', False)
        data = [
            ('Frontend', 'frontend', [('HTML5', 90), ('CSS3', 85), ('JavaScript', 75)]),
            ('Backend', 'backend', [('Python', 80), ('Django', 70), ('SQL / SQLite', 65)]),
            ('Tools', 'tools', [('Git & GitHub', 80), ('VS Code', 85), ('Responsive Design', 70)]),
        ]
        for i, (name, icon, skills) in enumerate(data, start=1):
            category = SkillCategory.objects.create(name=name, icon=icon, order=i)
            for j, (skill, level) in enumerate(skills, start=1):
                Skill.objects.create(category=category, name=skill, level=level, order=j)
        for i, name in enumerate(['REST APIs', 'PostgreSQL', 'Deployment', 'Testing', 'Accessibility'], start=1):
            LearningItem.objects.create(name=name, order=i)
        self.report('skills', True)

    def seed_services(self):
        if Service.objects.exists():
            return self.report('services', False)
        data = [
            ('Responsive Websites', 'responsive', 'Clean, fast websites that look good on phones, tablets and desktops.'),
            ('Django Web Apps', 'code', 'Complete applications with a database, user features and a secure backend.'),
            ('Admin Panels', 'database', 'Easy dashboards so you can update your own content without touching code.'),
            ('Redesign & Fixes', 'redesign', 'Improving the look, speed and layout of an existing website.'),
            ('SEO Basics', 'seo', 'Page titles, descriptions and clean structure so search engines understand your site.'),
            ('Maintenance', 'maintenance', 'Regular updates and small changes to keep your website running smoothly.'),
        ]
        for i, (title, icon, text) in enumerate(data, start=1):
            Service.objects.create(title=title, icon=icon, description=text, order=i)
        self.report('services', True)

    def seed_projects(self):
        if Project.objects.exists():
            return self.report('projects', False)
        data = [
            ('Personal Portfolio', 'blue', 'A responsive portfolio website with an admin-managed content system.', 'Django, HTML, CSS, JavaScript', True),
            ('Task Manager App', 'purple', 'Add, edit and complete daily tasks with user login and a clean dashboard.', 'Python, Django, SQLite', True),
            ('Weather Dashboard', 'teal', 'Search any city and see live weather, built with JavaScript and a public API.', 'JavaScript, API, CSS', True),
            ('Student Record System', 'teal', 'A Python program that stores, searches and updates student records.', 'Python, Files', False),
            ('Blog Platform', 'blue', 'A blog with categories, comments and an admin panel for writing posts.', 'Django, SQLite, Bootstrap', False),
            ('Quiz Game', 'purple', 'An interactive quiz with a timer, score tracking and instant feedback.', 'JavaScript, HTML, CSS', False),
        ]
        for i, (title, color, summary, tech, featured) in enumerate(data, start=1):
            Project.objects.create(title=title, color=color, summary=summary,
                                   technologies=tech, is_featured=featured, order=i)
        self.report('projects', True)

    def seed_experience(self):
        if Experience.objects.exists():
            return self.report('experience', False)
        data = [
            ('Freelance Web Developer', 'Self-employed, Remote', '2025 - Present', 'work',
             'Built responsive websites for small clients using HTML, CSS and JavaScript.\n'
             'Developed Django projects with a database and an admin panel.'),
            ('Web Development Intern', 'Company Name, Faisalabad', '2025', 'work',
             'Worked with a team to fix bugs and improve page layouts.\n'
             'Learned Git workflows and code reviews.'),
            ('BS Computer Science', 'University Name, Faisalabad', '2023 - Present', 'education',
             'Studying data structures, databases, web technologies and software engineering.\n'
             'Currently in the 5th semester.'),
        ]
        for i, (title, org, period, kind, text) in enumerate(data, start=1):
            Experience.objects.create(title=title, organization=org, period=period,
                                      kind=kind, description=text, order=i)
        self.report('experience', True)

    def seed_certifications(self):
        if Certification.objects.exists():
            return self.report('certifications', False)
        data = [
            ('Web Development Certificate', 'Issuing Platform', '2025'),
            ('Python Programming', 'Issuing Platform', '2025'),
            ('JavaScript Fundamentals', 'Issuing Platform', '2024'),
        ]
        for i, (title, issuer, year) in enumerate(data, start=1):
            Certification.objects.create(title=title, issuer=issuer, year=year, order=i)
        self.report('certifications', True)