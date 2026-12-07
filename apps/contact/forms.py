import re

from django import forms

PHONE_RE = re.compile(r'^[0-9+ ]+$')


class ContactForm(forms.Form):
    name = forms.CharField(
        label='Your name',
        max_length=100,
        error_messages={'required': 'Please enter your name.'},
        widget=forms.TextInput(attrs={
            'class': 'form__input', 'placeholder': 'Your full name',
            'autocomplete': 'name',
        }),
    )
    email = forms.EmailField(
        label='Email address',
        error_messages={
            'required': 'Please enter your email address.',
            'invalid': 'Please enter a valid email address.',
        },
        widget=forms.EmailInput(attrs={
            'class': 'form__input', 'placeholder': 'you@example.com',
            'autocomplete': 'email',
        }),
    )
    phone = forms.CharField(
        label='Phone (optional)',
        required=False,
        max_length=30,
        widget=forms.TextInput(attrs={
            'class': 'form__input', 'placeholder': '+92 300 1234567',
            'autocomplete': 'tel', 'inputmode': 'tel',
        }),
    )
    subject = forms.CharField(
        label='Subject',
        min_length=3,
        max_length=150,
        error_messages={
            'required': 'Please enter a subject.',
            'min_length': 'The subject is too short (at least 3 characters).',
        },
        widget=forms.TextInput(attrs={
            'class': 'form__input', 'placeholder': 'What is this about?',
        }),
    )
    message = forms.CharField(
        label='Message',
        min_length=10,
        max_length=2000,
        error_messages={
            'required': 'Please write a message.',
            'min_length': 'Your message is too short (at least 10 characters).',
            'max_length': 'Your message is too long (at most 2000 characters).',
        },
        widget=forms.Textarea(attrs={
            'class': 'form__input', 'rows': 6,
            'placeholder': 'Tell me about your project or idea...',
        }),
    )
    # Hidden spam trap: real visitors never see it, so they never fill it
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'tabindex': '-1', 'autocomplete': 'off'}),
    )

    def clean_name(self):
        name = ' '.join(self.cleaned_data['name'].split())
        if len(name) < 2:
            raise forms.ValidationError('Your name is too short (at least 2 characters).')
        if not all(ch.isalpha() or ch in " .'-" for ch in name):
            raise forms.ValidationError('Your name can contain letters and spaces only.')
        return name

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        if phone and not PHONE_RE.match(phone):
            raise forms.ValidationError('The phone number can contain digits, spaces and a plus sign only.')
        return phone