from django.conf import settings
from django.db.utils import DatabaseError
from django.shortcuts import render

from .models import SiteSetting


class MaintenanceModeMiddleware:
    """Shows a 'back soon' page to visitors while maintenance mode is on."""

    def __init__(self, get_response):
        self.get_response = get_response
        # The admin and the static/media files stay reachable, so you can never lock yourself out
        self.always_open = ('/' + settings.ADMIN_URL, '/static/', '/media/')

    def __call__(self, request):
        if not request.path.startswith(self.always_open):
            user = getattr(request, 'user', None)
            is_staff = bool(user and user.is_authenticated and user.is_staff)
            if not is_staff:
                try:
                    site = SiteSetting.load()
                except DatabaseError:
                    site = None
                if site and site.maintenance_mode:
                    response = render(request, 'maintenance.html', status=503)
                    response['Retry-After'] = '3600'
                    return response
        return self.get_response(request)