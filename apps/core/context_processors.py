from apps.resume.models import CVFile

from .models import Profile, SiteSetting, SocialLink
from .seo import person_jsonld


def site_data(request):
    profile = Profile.load()
    social_links = list(SocialLink.objects.filter(is_active=True))

    # The three icons under the hero buttons, in this order
    hero_social = [
        link for key in ('linkedin', 'email', 'github')
        for link in social_links if link.icon == key
    ]

    return {
        'profile': profile,
        'site': SiteSetting.load(),
        'social_links': social_links,
        'hero_social': hero_social,
        'has_cv': CVFile.objects.filter(is_active=True).exists(),
        'person_jsonld': person_jsonld(request, profile, social_links),
    }