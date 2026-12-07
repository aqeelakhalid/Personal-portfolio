from django.conf import settings
from django.core.mail import EmailMessage

from apps.core.models import Profile

REPLY_TIME_TEXT = 'usually within 2 to 3 days'


def one_line(text):
    """Remove line breaks, so visitor text can never break an email header."""
    return ' '.join(str(text).split())


def send_owner_notification(msg):
    """Email to the owner. Pressing Reply answers the visitor directly."""
    profile = Profile.load()
    body = (
        'You have a new message from your portfolio website.\n\n'
        f'Name: {msg.name}\n'
        f'Email: {msg.email}\n'
        f'Phone: {msg.phone or "-"}\n'
        f'Subject: {msg.subject}\n\n'
        f'{msg.message}\n'
    )
    EmailMessage(
        subject=f'Portfolio contact: {one_line(msg.subject)}',
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[profile.email],
        reply_to=[msg.email],
    ).send(fail_silently=False)


def send_visitor_confirmation(msg):
    """Automatic thank-you email to the visitor."""
    profile = Profile.load()
    body = (
        f'Hello {msg.name},\n\n'
        f'Thank you for contacting me. I have received your message about "{one_line(msg.subject)}" '
        f'and I will reply as soon as I can, {REPLY_TIME_TEXT}.\n\n'
        f'Best regards,\n{profile.full_name}\n'
    )
    EmailMessage(
        subject='Thank you for your message',
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[msg.email],
        reply_to=[profile.email],
    ).send(fail_silently=False)

