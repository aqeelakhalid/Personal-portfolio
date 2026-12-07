from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

ALL = ('view', 'add', 'change', 'delete')

# app label -> {model name: allowed actions}
EDITOR_PERMISSIONS = {
    'about': {'certification': ALL, 'corevalue': ALL},
    'contact': {'contactmessage': ('view', 'change', 'delete')},
    'core': {'profile': ('view', 'change'), 'sociallink': ALL, 'testimonial': ALL},
    'experience': {'experience': ALL},
    'projects': {'project': ALL},
    'resume': {'cvfile': ALL, 'cvdownloadlog': ('view',)},
    'services': {'service': ALL, 'processstep': ALL, 'faq': ALL},
    'skills': {'skillcategory': ALL, 'skill': ALL, 'learningitem': ALL},
}


class Command(BaseCommand):
    help = 'Create or refresh the "Editor" group (content only: no users, no site settings).'

    def handle(self, *args, **options):
        group, _ = Group.objects.get_or_create(name='Editor')
        permissions = []
        for app_label, models in EDITOR_PERMISSIONS.items():
            for model, actions in models.items():
                for action in actions:
                    permission = Permission.objects.filter(
                        content_type__app_label=app_label,
                        codename=f'{action}_{model}',
                    ).first()
                    if permission:
                        permissions.append(permission)
                    else:
                        self.stdout.write(self.style.WARNING(f'Missing permission: {action}_{model}'))
        group.permissions.set(permissions)
        self.stdout.write(self.style.SUCCESS(f'Editor group ready with {len(permissions)} permissions.'))