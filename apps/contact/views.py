import logging
from datetime import timedelta

from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone

from apps.core.utils import get_client_ip
from apps.services.models import Service

from .emails import send_owner_notification, send_visitor_confirmation
from .forms import ContactForm
from .models import ContactMessage

logger = logging.getLogger(__name__)

MAX_MESSAGES_PER_HOUR = 5
SUCCESS_TEXT = 'Thank you! Your message has been sent. I will reply soon.'


def requested_subject(request):
    """Subject for 'Request this service' links, only for real active services."""
    title = request.GET.get('service', '').strip()
    if title and Service.objects.filter(title=title, is_active=True).exists():
        return f'Request: {title}'
    return ''


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            ip = get_client_ip(request)
            fields = {
                'name': data['name'],
                'email': data['email'],
                'phone': data['phone'],
                'subject': data['subject'],
                'message': data['message'],
                'ip_address': ip,
            }

            if data['website']:
                # Hidden spam-trap field was filled: keep it as spam, send no emails
                ContactMessage.objects.create(status='spam', **fields)
                messages.success(request, SUCCESS_TEXT)
                return redirect('contact:contact')

            recent = ContactMessage.objects.filter(
                ip_address=ip,
                received_at__gte=timezone.now() - timedelta(hours=1),
            ).count() if ip else 0

            if recent >= MAX_MESSAGES_PER_HOUR:
                form.add_error(None, 'You have sent several messages in a short time. Please try again later.')
            else:
                saved = ContactMessage.objects.create(**fields)

                problems = []
                for label, send in (('owner', send_owner_notification), ('visitor', send_visitor_confirmation)):
                    try:
                        send(saved)
                    except Exception as exc:  # the message is already safe in the database
                        logger.exception('Contact email to %s failed', label)
                        problems.append(f'{label}: {exc}')
                if problems:
                    saved.email_error = ' | '.join(problems)[:300]
                    saved.save(update_fields=['email_error'])

                messages.success(request, SUCCESS_TEXT)
                return redirect('contact:contact')
    else:
        form = ContactForm(initial={'subject': requested_subject(request)})

    return render(request, 'contact/contact.html', {'form': form})