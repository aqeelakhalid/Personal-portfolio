from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models

MAX_CV_SIZE = 5 * 1024 * 1024  # 5 MB


def validate_cv_size(file):
    if file.size > MAX_CV_SIZE:
        raise ValidationError('The CV file must be 5 MB or smaller.')


class CVFile(models.Model):
    title = models.CharField(max_length=100, default='My CV')
    file = models.FileField(
        upload_to='cv/',
        validators=[FileExtensionValidator(['pdf']), validate_cv_size],
        help_text='PDF only, up to 5 MB.',
    )
    is_active = models.BooleanField(
        default=False,
        help_text='Only one CV can be active. Ticking this switches the others off.',
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    download_count = models.PositiveIntegerField(default=0, editable=False)
    last_downloaded = models.DateTimeField(null=True, blank=True, editable=False)

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'CV file'
        verbose_name_plural = 'CV files'

    def __str__(self):
        return f'{self.title} (active)' if self.is_active else self.title

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_active:
            CVFile.objects.exclude(pk=self.pk).update(is_active=False)


class CVDownloadLog(models.Model):
    cv = models.ForeignKey(CVFile, on_delete=models.CASCADE, related_name='downloads')
    downloaded_at = models.DateTimeField(auto_now_add=True)
    source_page = models.CharField(max_length=50, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-downloaded_at']
        verbose_name = 'CV download'
        verbose_name_plural = 'CV downloads'

    def __str__(self):
        return f'{self.cv.title} downloaded on {self.downloaded_at:%Y-%m-%d %H:%M}'