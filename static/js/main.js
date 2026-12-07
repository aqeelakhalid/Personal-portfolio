/* ==========================================================
   main.js — Theme toggle, mobile menu, header shadow
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {

    /* ---------- 1. Theme toggle (light / dark) ---------- */
    var root = document.documentElement;
    var themeButton = document.getElementById('theme-toggle');

    function setTheme(theme) {
        root.setAttribute('data-theme', theme);
        try {
            localStorage.setItem('theme', theme);
        } catch (e) {}
    }

    if (themeButton) {
        themeButton.addEventListener('click', function () {
            var current = root.getAttribute('data-theme');
            setTheme(current === 'dark' ? 'light' : 'dark');
        });
    }

    /* ---------- 2. Mobile menu ---------- */
    var navToggle = document.getElementById('nav-toggle');
    var nav = document.getElementById('primary-nav');

    function openMenu() {
        nav.classList.add('is-open');
        navToggle.setAttribute('aria-expanded', 'true');
        navToggle.setAttribute('aria-label', 'Close menu');
    }

    function closeMenu() {
        nav.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
        navToggle.setAttribute('aria-label', 'Open menu');
    }

    if (navToggle && nav) {
        navToggle.addEventListener('click', function () {
            if (nav.classList.contains('is-open')) {
                closeMenu();
            } else {
                openMenu();
            }
        });

        // Close the menu after a link is clicked
        nav.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', closeMenu);
        });

        // Close the menu with the Escape key
        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape') {
                closeMenu();
            }
        });

        // Close the menu if the window becomes wide again
        window.addEventListener('resize', function () {
            if (window.innerWidth > 900) {
                closeMenu();
            }
        });
    }

    /* ---------- 3. Header shadow after scrolling ---------- */
    var header = document.getElementById('site-header');

    function updateHeader() {
        if (!header) return;
        if (window.scrollY > 10) {
            header.classList.add('is-scrolled');
        } else {
            header.classList.remove('is-scrolled');
        }
    }

    updateHeader();
    window.addEventListener('scroll', updateHeader, { passive: true });

});

/* ---------- Back-to-top button ---------- */
document.addEventListener('DOMContentLoaded', function () {
    var backToTop = document.getElementById('back-to-top');
    if (!backToTop) return;

    function toggleButton() {
        if (window.scrollY > 400) {
            backToTop.classList.add('is-visible');
        } else {
            backToTop.classList.remove('is-visible');
        }
    }

    toggleButton();
    window.addEventListener('scroll', toggleButton, { passive: true });

    backToTop.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
});

/* ---------- Scroll reveal and animated counters ---------- */
document.addEventListener('DOMContentLoaded', function () {
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var canObserve = 'IntersectionObserver' in window;

    // If animations are off (or unsupported), keep everything visible as plain text
    if (reduceMotion || !canObserve) return;

    /* --- Scroll reveal --- */
    var revealObserver = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });

    document.querySelectorAll('[data-reveal]').forEach(function (el) {
        var rect = el.getBoundingClientRect();
        // Elements already on screen when the page opens stay visible
        if (rect.top < window.innerHeight) return;

        var delay = el.getAttribute('data-delay');
        if (delay) el.style.transitionDelay = delay + 'ms';

        el.classList.add('reveal');
        revealObserver.observe(el);
    });

    /* --- Animated counters --- */
    function animateCount(el) {
        var target = parseInt(el.getAttribute('data-count'), 10);
        if (isNaN(target)) return;

        var duration = 1500;
        var start = null;

        function step(timestamp) {
            if (start === null) start = timestamp;
            var progress = Math.min((timestamp - start) / duration, 1);
            var eased = 1 - Math.pow(1 - progress, 3);   // slows down at the end
            el.textContent = Math.round(target * eased);
            if (progress < 1) requestAnimationFrame(step);
        }

        requestAnimationFrame(step);
    }

    var counterObserver = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                animateCount(entry.target);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.6 });

    document.querySelectorAll('[data-count]').forEach(function (el) {
        el.textContent = '0';
        counterObserver.observe(el);
    });
});