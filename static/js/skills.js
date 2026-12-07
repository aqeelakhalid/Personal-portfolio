/* ==========================================================
   skills.js — Category filter and animated skill bars
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {
    var grid = document.querySelector('.skills-grid');
    if (!grid) return;

    /* ---------- Category filter (only the buttons next to the skills) ---------- */
    var scope = grid.closest('section') || document;
    var buttons = scope.querySelectorAll('.filter-btn');
    var cards = grid.querySelectorAll('.card');

    buttons.forEach(function (button) {
        button.addEventListener('click', function () {
            var filter = button.getAttribute('data-filter');

            buttons.forEach(function (b) {
                b.classList.remove('is-active');
                b.setAttribute('aria-pressed', 'false');
            });
            button.classList.add('is-active');
            button.setAttribute('aria-pressed', 'true');

            cards.forEach(function (card) {
                card.hidden = !(filter === 'all' || card.getAttribute('data-category') === filter);
            });
        });
    });

    /* ---------- Bars fill when they scroll into view ---------- */
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduceMotion || !('IntersectionObserver' in window)) return;

    var observer = new IntersectionObserver(function (entries, obs) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.remove('skill--pending');
                obs.unobserve(entry.target);
            }
        });
    }, { threshold: 0.4 });

    grid.querySelectorAll('.skill').forEach(function (skill) {
        var card = skill.closest('.card');
        var position = card ? Array.prototype.indexOf.call(card.querySelectorAll('.skill'), skill) : 0;
        skill.style.setProperty('--bar-delay', (position * 120) + 'ms');
        skill.classList.add('skill--pending');
        observer.observe(skill);
    });
});