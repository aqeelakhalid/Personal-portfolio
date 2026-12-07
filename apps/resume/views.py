import re

from django.db.models import F
from django.http import FileResponse, Http404
from django.utils import timezone

from apps.core.models import Profile
from apps.core.utils import get_client_ip

from .models import CVDownloadLog, CVFile


def download_cv(request):
    cv = CVFile.objects.filter(is_active=True).first()
    if cv is None:
        raise Http404('No active CV.')

    try:
        file_handle = cv.file.open('rb')
    except FileNotFoundError:
        raise Http404('The CV file is missing.')

    # Record the download
    CVDownloadLog.objects.create(
        cv=cv,
        source_page=request.GET.get('from', '')[:50],
        ip_address=get_client_ip(request),
    )
    CVFile.objects.filter(pk=cv.pk).update(
        download_count=F('download_count') + 1,
        last_downloaded=timezone.now(),
    )

    name = re.sub(r'[^A-Za-z0-9]+', '_', Profile.load().full_name).strip('_') or 'My'
    return FileResponse(file_handle, as_attachment=True, filename=f'{name}_CV.pdf')

def view_cv(request):
    """Show the active CV inside the browser (the footer opens it in a new tab).
    This is only viewing, so it is not counted as a download."""
    cv = CVFile.objects.filter(is_active=True).first()
    if cv is None:
        raise Http404('No active CV.')

    try:
        file_handle = cv.file.open('rb')
    except FileNotFoundError:
        raise Http404('The CV file is missing.')

    name = re.sub(r'[^A-Za-z0-9]+', '_', Profile.load().full_name).strip('_') or 'My'
    return FileResponse(file_handle, as_attachment=False, filename=f'{name}_CV.pdf', content_type='application/pdf')