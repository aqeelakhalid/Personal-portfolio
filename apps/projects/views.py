from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from django.views.decorators.vary import vary_on_headers

from apps.core.models import Profile
from apps.core.seo import project_jsonld

from .models import Project, ProjectCategory

PAGE_SIZE = 6


@vary_on_headers('X-Requested-With')
def projects(request):
    categories = list(
        ProjectCategory.objects.filter(projects__is_active=True).distinct()
    )

    selected = request.GET.get('category', '')
    if selected not in [category.slug for category in categories]:
        selected = ''

    queryset = Project.objects.filter(is_active=True).select_related('project_category')
    if selected:
        queryset = queryset.filter(project_category__slug=selected)

    page_obj = Paginator(queryset, PAGE_SIZE).get_page(request.GET.get('page'))

    context = {
        'categories': categories,
        'selected': selected,
        'page_obj': page_obj,
    }

    # The filter buttons and page links load only the grid, without reloading the page
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'projects/_grid.html', context)
    return render(request, 'projects/projects.html', context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_active=True)

    # Previous / next project, in the same order as the Projects page
    active = list(Project.objects.filter(is_active=True))
    index = active.index(project)
    previous_project = active[index - 1] if index > 0 else None
    next_project = active[index + 1] if index < len(active) - 1 else None

    return render(request, 'projects/project_detail.html', {
        'project': project,
        'previous_project': previous_project,
        'next_project': next_project,
        'project_jsonld': project_jsonld(request, project, Profile.load()),
    })