from django.core.management.base import BaseCommand

from apps.projects.models import Project, ProjectCategory

CATEGORIES = [('Web', 1), ('Python', 2), ('Design', 3)]


class Command(BaseCommand):
    help = 'Create starter project categories and assign existing projects (safe to run more than once).'

    def handle(self, *args, **options):
        made = {}
        for name, order in CATEGORIES:
            made[name], _ = ProjectCategory.objects.get_or_create(name=name, defaults={'order': order})

        assigned = 0
        for project in Project.objects.filter(project_category__isnull=True):
            techs = [t.lower() for t in project.tech_list]
            if any(t in ('django', 'html', 'css', 'javascript', 'bootstrap') for t in techs):
                project.project_category = made['Web']
            elif 'python' in techs:
                project.project_category = made['Python']
            else:
                continue
            project.save()
            assigned += 1

        self.stdout.write(self.style.SUCCESS(f'Categories ready. Assigned {assigned} project(s).'))