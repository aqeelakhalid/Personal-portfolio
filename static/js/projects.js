/* ==========================================================
   projects.js — Category filter and pagination without reloading
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {
    var results = document.getElementById('projects-results');
    if (!results) return;

    var section = results.closest('section');
    var bar = section ? section.querySelector('.filter-bar') : null;

    // On the separate Projects page the address bar follows the filter.
    // On the one-page Home it stays untouched.
    var onProjectsPage = window.location.pathname.replace(/\/+$/, '') === '/projects';

    function markActive(url) {
        if (!bar) return;
        var category = new URL(url, window.location.href).searchParams.get('category') || '';
        bar.querySelectorAll('.filter-btn').forEach(function (button) {
            button.classList.toggle('is-active', (button.getAttribute('data-filter') || '') === category);
        });
    }

    function load(url, push, scroll) {
        results.classList.add('is-loading');
        fetch(url, { headers: { 'X-Requested-With': 'XMLHttpRequest' } })
            .then(function (response) {
                if (!response.ok) throw new Error('Request failed');
                return response.text();
            })
            .then(function (html) {
                results.innerHTML = html;
                results.classList.remove('is-loading');
                markActive(url);
                if (push && onProjectsPage) window.history.pushState({}, '', url);
                if (scroll) results.scrollIntoView({ behavior: 'smooth', block: 'start' });
            })
            .catch(function () {
                // If anything goes wrong, fall back to a normal page load
                window.location.href = url;
            });
    }

    document.addEventListener('click', function (event) {
        var link = event.target.closest('a');
        if (!link) return;
        var inBar = bar && bar.contains(link);
        var inPager = results.contains(link) && link.closest('.pagination');
        if (!inBar && !inPager) return;
        if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        load(link.href, true, !!inPager);
    });

    if (onProjectsPage) {
        window.addEventListener('popstate', function () {
            load(window.location.href, false, false);
        });
    }
});