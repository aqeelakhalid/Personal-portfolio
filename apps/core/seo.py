import json


def dumps(data):
    """JSON for a <script type="application/ld+json"> tag (safe against </script> tricks)."""
    text = json.dumps(data, ensure_ascii=False)
    return text.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')


def absolute(request, path):
    return f'{request.scheme}://{request.get_host()}{path}'


def person_jsonld(request, profile, social_links):
    data = {
        '@context': 'https://schema.org',
        '@type': 'Person',
        'name': profile.full_name,
        'jobTitle': profile.role,
        'url': absolute(request, '/'),
        'description': profile.short_intro,
    }
    if profile.photo:
        data['image'] = absolute(request, profile.photo.url)
    same_as = [link.url for link in social_links if link.url.startswith('http')]
    if same_as:
        data['sameAs'] = same_as
    return dumps(data)


def project_jsonld(request, project, profile):
    data = {
        '@context': 'https://schema.org',
        '@type': 'CreativeWork',
        'name': project.title,
        'description': project.summary,
        'url': absolute(request, project.get_absolute_url()),
        'author': {'@type': 'Person', 'name': profile.full_name},
    }
    if project.thumbnail:
        data['image'] = absolute(request, project.thumbnail.url)
    if project.tech_list:
        data['keywords'] = ', '.join(project.tech_list)
    same_as = [url for url in (project.github_url, project.live_url) if url]
    if same_as:
        data['sameAs'] = same_as
    return dumps(data)