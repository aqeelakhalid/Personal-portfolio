/* ==========================================================
   contact.js — Instant validation, "Sending..." state, service requests
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {
    var form = document.querySelector('.contact-form-card form');
    if (!form) return;

    var button = form.querySelector('button[type="submit"]');
    var buttonText = button ? button.textContent : '';

    var rules = {
        name: function (value) {
            value = value.trim();
            if (value.length < 2) return 'Your name is too short (at least 2 characters).';
            if (!/^[\p{L} .'\-]+$/u.test(value)) return 'Your name can contain letters and spaces only.';
            return '';
        },
        email: function (value) {
            value = value.trim();
            if (!value) return 'Please enter your email address.';
            if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) return 'Please enter a valid email address.';
            return '';
        },
        phone: function (value) {
            value = value.trim();
            if (value && !/^[0-9+ ]+$/.test(value)) return 'The phone number can contain digits, spaces and a plus sign only.';
            return '';
        },
        subject: function (value) {
            value = value.trim();
            if (!value) return 'Please enter a subject.';
            if (value.length < 3) return 'The subject is too short (at least 3 characters).';
            return '';
        },
        message: function (value) {
            value = value.trim();
            if (!value) return 'Please write a message.';
            if (value.length < 10) return 'Your message is too short (at least 10 characters).';
            if (value.length > 2000) return 'Your message is too long (at most 2000 characters).';
            return '';
        }
    };

    function clearError(field) {
        var group = field.closest('.form__group');
        if (!group) return;
        group.classList.remove('form__group--invalid');
        field.removeAttribute('aria-invalid');
        group.querySelectorAll('.form__error').forEach(function (el) { el.remove(); });
    }

    function showError(field, text) {
        var group = field.closest('.form__group');
        if (!group) return;
        clearError(field);
        group.classList.add('form__group--invalid');
        field.setAttribute('aria-invalid', 'true');
        var p = document.createElement('p');
        p.className = 'form__error';
        p.setAttribute('role', 'alert');
        p.textContent = text;
        group.appendChild(p);
    }

    function check(field) {
        var rule = rules[field.name];
        if (!rule) return true;
        var message = rule(field.value);
        if (message) {
            showError(field, message);
            return false;
        }
        clearError(field);
        return true;
    }

    Object.keys(rules).forEach(function (name) {
        var field = form.elements[name];
        if (!field) return;
        field.addEventListener('blur', function () {
            if (field.value.trim() !== '' || name === 'name' || name === 'email') {
                check(field);
            }
        });
        field.addEventListener('input', function () {
            if (field.closest('.form__group--invalid')) check(field);
        });
    });

    // Character counter for the message
    var messageField = form.elements.message;
    var counter = document.getElementById('message-count');
    if (messageField && counter) {
        var updateCount = function () {
            counter.textContent = messageField.value.length + ' / 2000';
        };
        messageField.addEventListener('input', updateCount);
        updateCount();
    }

    // "Request this service" buttons fill in the subject, then the page scrolls to the form
    document.addEventListener('click', function (event) {
        var link = event.target.closest('[data-request-service]');
        if (!link) return;
        var subject = form.elements.subject;
        if (subject) {
            subject.value = 'Request: ' + link.getAttribute('data-request-service');
            clearError(subject);
        }
    });

    form.addEventListener('submit', function (event) {
        var firstInvalid = null;
        Object.keys(rules).forEach(function (name) {
            var field = form.elements[name];
            if (field && !check(field) && !firstInvalid) firstInvalid = field;
        });

        if (firstInvalid) {
            event.preventDefault();
            firstInvalid.focus();
            return;
        }

        if (button) {
            button.classList.add('is-loading');
            button.setAttribute('aria-busy', 'true');
            button.textContent = 'Sending...';
            button.disabled = true;
        }
    });

    // If the visitor comes back with the browser's Back button, reset the button
    window.addEventListener('pageshow', function () {
        if (button) {
            button.classList.remove('is-loading');
            button.removeAttribute('aria-busy');
            button.textContent = buttonText;
            button.disabled = false;
        }
    });
});