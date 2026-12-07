/* ==========================================================
   home.js — JavaScript used only on the Home page
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {

    /* ---------- Typing effect ---------- */
    var typingEl = document.getElementById('typing-text');
    if (!typingEl) return;

    var words = typingEl.dataset.words.split('|');
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // If the visitor disabled animations, keep the plain text
    if (reduceMotion || words.length < 2) return;

    var wordIndex = 0;
    var charIndex = 0;
    var isDeleting = false;

    function tick() {
        var word = words[wordIndex];

        if (!isDeleting) {
            // Typing forward
            charIndex++;
            typingEl.textContent = word.slice(0, charIndex);

            if (charIndex === word.length) {
                isDeleting = true;
                setTimeout(tick, 1600);   // pause when the word is complete
                return;
            }
            setTimeout(tick, 90);
        } else {
            // Deleting
            charIndex--;
            typingEl.textContent = word.slice(0, charIndex);

            if (charIndex === 0) {
                isDeleting = false;
                wordIndex = (wordIndex + 1) % words.length;
                setTimeout(tick, 400);    // short pause before the next word
                return;
            }
            setTimeout(tick, 45);
        }
    }

    typingEl.textContent = '';
    tick();

});


/* ---------- Testimonials slider ---------- */
document.addEventListener('DOMContentLoaded', function () {
    var slider = document.getElementById('testimonial-slider');
    if (!slider) return;

    var track = slider.querySelector('.slider__track');
    var slides = slider.querySelectorAll('.slider__slide');
    var dotsWrap = slider.querySelector('.slider__dots');
    var controls = slider.querySelector('.slider__controls');
    var prevBtn = slider.querySelector('[data-slider-prev]');
    var nextBtn = slider.querySelector('[data-slider-next]');
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // With only one testimonial there is nothing to slide
    if (slides.length < 2) {
        if (controls) controls.hidden = true;
        return;
    }

    var index = 0;
    var timer = null;
    var dots = [];

    // Build one dot button per slide
    slides.forEach(function (slide, i) {
        var dot = document.createElement('button');
        dot.type = 'button';
        dot.className = 'slider__dot';
        dot.setAttribute('aria-label', 'Go to testimonial ' + (i + 1));
        dot.addEventListener('click', function () {
            goTo(i);
            restartAutoplay();
        });
        dotsWrap.appendChild(dot);
        dots.push(dot);
    });

    function goTo(i) {
        index = (i + slides.length) % slides.length;
        track.style.transform = 'translateX(-' + (index * 100) + '%)';

        slides.forEach(function (slide, j) {
            slide.setAttribute('aria-hidden', j === index ? 'false' : 'true');
        });

        dots.forEach(function (dot, j) {
            dot.classList.toggle('is-active', j === index);
            if (j === index) {
                dot.setAttribute('aria-current', 'true');
            } else {
                dot.removeAttribute('aria-current');
            }
        });
    }

    function startAutoplay() {
        if (reduceMotion) return;
        stopAutoplay();
        timer = setInterval(function () {
            goTo(index + 1);
        }, 6000);
    }

    function stopAutoplay() {
        if (timer) {
            clearInterval(timer);
            timer = null;
        }
    }

    function restartAutoplay() {
        stopAutoplay();
        startAutoplay();
    }

    prevBtn.addEventListener('click', function () {
        goTo(index - 1);
        restartAutoplay();
    });

    nextBtn.addEventListener('click', function () {
        goTo(index + 1);
        restartAutoplay();
    });

    // Pause while the visitor is hovering or using the slider
    slider.addEventListener('mouseenter', stopAutoplay);
    slider.addEventListener('mouseleave', startAutoplay);
    slider.addEventListener('focusin', stopAutoplay);
    slider.addEventListener('focusout', startAutoplay);

    // Keyboard arrows
    slider.addEventListener('keydown', function (event) {
        if (event.key === 'ArrowLeft') {
            goTo(index - 1);
        } else if (event.key === 'ArrowRight') {
            goTo(index + 1);
        }
    });

    // Swipe on touch screens
    var touchStartX = 0;

    slider.addEventListener('touchstart', function (event) {
        touchStartX = event.changedTouches[0].clientX;
    }, { passive: true });

    slider.addEventListener('touchend', function (event) {
        var distance = event.changedTouches[0].clientX - touchStartX;
        if (Math.abs(distance) > 50) {
            goTo(distance < 0 ? index + 1 : index - 1);
            restartAutoplay();
        }
    }, { passive: true });

    goTo(0);
    startAutoplay();
});