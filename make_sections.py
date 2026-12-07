"""One-time helper: builds templates/sections/*.html from your six page templates.

Run it from the project folder:  python make_sections.py
It only creates NEW files in templates/sections/ and makes one small link
change in templates/projects/_grid.html. Nothing else is touched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATES = ROOT / 'templates'
OUT = TEMPLATES / 'sections'

BANNER = re.compile(r'\s*<!-- =+ PAGE BANNER =+ -->\s*<section class="page-header">.*?</section>\s*', re.S)
CONTACT_LINK = "{% url 'contact:contact' %}"
HOME_CONTACT = "{% url 'core:home' %}#contact"

# name: (source page, specific replacements, change contact links to #contact?)
SECTIONS = {
    'about': ('about/about.html', [], True),
    'skills': ('skills/skills.html', [
        ('{% if categories|length > 1 %}', '{% if skill_categories|length > 1 %}'),
        ('{% for category in categories %}', '{% for category in skill_categories %}'),
    ], True),
    'services': ('services/services.html', [
        ('<a href="{% url \'contact:contact\' %}?service={{ service.title|urlencode }}" class="card__action">',
         '<a href="{% url \'core:home\' %}#contact" class="card__action" data-request-service="{{ service.title }}">'),
    ], True),
    'projects': ('projects/projects.html', [
        ('href="?category={{ category.slug }}"',
         'href="{% url \'projects:projects\' %}?category={{ category.slug }}"'),
    ], True),
    'experience': ('experience/experience.html', [], True),
    'contact': ('contact/contact.html', [
        ('<form method="post" class="form" novalidate>',
         '<form method="post" action="{% url \'contact:contact\' %}" class="form" novalidate>'),
    ], False),
}


def body_of(text):
    start = text.index('{% block content %}') + len('{% block content %}')
    end = text.index('{% endblock %}', start)
    return text[start:end]


def build():
    results = {}
    for name, (source, replacements, relink) in SECTIONS.items():
        path = TEMPLATES / source
        if not path.exists():
            sys.exit(f'Cannot find {path}')
        body = body_of(path.read_text(encoding='utf-8'))
        body, removed = BANNER.subn('\n', body, count=1)
        if removed != 1:
            sys.exit(f'{source}: could not find the page banner to remove.')
        for old, new in replacements:
            if old not in body:
                sys.exit(f'{source}: could not find this text:\n  {old}')
            body = body.replace(old, new)
        if relink:
            body = body.replace(CONTACT_LINK, HOME_CONTACT)
        results[name] = f'<div class="page-anchor" id="{name}">\n{body.strip()}\n</div>\n'

    grid = TEMPLATES / 'projects' / '_grid.html'
    grid_text = grid.read_text(encoding='utf-8')
    old_link = 'href="?{% if selected %}'
    if old_link in grid_text:
        grid_text = grid_text.replace(old_link, 'href="{% url \'projects:projects\' %}?{% if selected %}')
    return results, grid, grid_text


def main():
    results, grid, grid_text = build()
    OUT.mkdir(exist_ok=True)
    for name, content in results.items():
        (OUT / f'{name}.html').write_text(content, encoding='utf-8')
        print(f'Created templates/sections/{name}.html')
    grid.write_text(grid_text, encoding='utf-8')
    print('Updated templates/projects/_grid.html (links now work from the Home page)')
    print('Done.')


if __name__ == '__main__':
    main()