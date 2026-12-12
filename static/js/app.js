// Progressive enhancement only: every rule is still enforced by Django on the server.
(function () {
    'use strict';

    // Show / hide password
    document.querySelectorAll('[data-toggle-password]').forEach(function (button) {
        button.addEventListener('click', function () {
            var input = document.getElementById(button.dataset.togglePassword);
            var show = input.type === 'password';
            input.type = show ? 'text' : 'password';
            button.setAttribute('aria-pressed', show);
            button.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
            button.firstElementChild.className = show ? 'bi bi-eye-slash' : 'bi bi-eye';
        });
    });

    function fieldMessage(input) {
        var value = input.value;
        if (input.required && !value) return 'This field is required.';
        if (!value) return '';
        if (input.type === 'email' && !input.validity.valid) return 'Enter a valid email address.';
        if (input.type === 'tel' && !/^\+?\d{7,15}$/.test(value.trim())) {
            return 'Enter 7 to 15 digits, optionally starting with +.';
        }
        if (input.dataset.match && value !== document.getElementById(input.dataset.match).value) {
            return 'The passwords do not match.';
        }
        return '';
    }

    function validate(input) {
        var field = input.closest('.field');
        var message = fieldMessage(input);
        var box = field.querySelector('.field-error');
        if (!box) {
            box = document.createElement('div');
            box.className = 'field-error';
            box.id = input.id + '_live_error';
            box.setAttribute('aria-live', 'polite');
            field.appendChild(box);
        }
        box.textContent = message;
        field.classList.toggle('has-error', !!message);
        field.classList.toggle('is-ok', !message && !!input.dataset.match && !!input.value);
        input.setAttribute('aria-invalid', !!message);
    }

    document.querySelectorAll('.field .form-control').forEach(function (input) {
        input.addEventListener('blur', function () { if (input.value) validate(input); });
        input.addEventListener('invalid', function () { validate(input); });
        input.addEventListener('input', function () {
            if (input.closest('.field').classList.contains('has-error') || input.dataset.match) validate(input);
        });
    });

    // Live password requirements
    document.querySelectorAll('[data-checks]').forEach(function (list) {
        var input = document.getElementById(list.dataset.checks);
        input.addEventListener('input', function () {
            list.querySelector('[data-rule="length"]').classList.toggle('met', input.value.length >= 8);
            list.querySelector('[data-rule="number"]').classList.toggle('met', /\D/.test(input.value));
        });
    });

    // Confirmation dialog for activate / deactivate
    var modalElement = document.getElementById('confirmModal');
    if (modalElement) {
        var pending = null;
        document.querySelectorAll('form[data-confirm]').forEach(function (form) {
            form.addEventListener('submit', function (event) {
                event.preventDefault();
                if (!window.bootstrap) {
                    if (window.confirm(form.dataset.confirm)) form.submit();
                    return;
                }
                pending = form;
                var ok = document.getElementById('confirmOk');
                ok.textContent = form.dataset.action;
                ok.className = 'btn ' + (form.dataset.action === 'Deactivate' ? 'btn-danger' : 'btn-success');
                document.getElementById('confirmTitle').textContent = form.dataset.action + ' user';
                document.getElementById('confirmText').textContent = form.dataset.confirm;
                bootstrap.Modal.getOrCreateInstance(modalElement).show();
            });
        });
        document.getElementById('confirmOk').addEventListener('click', function () {
            this.disabled = true;
            pending.submit();
        });
    }

    // Loading state: stops double submits and shows that something is happening
    document.querySelectorAll('form:not([data-confirm])').forEach(function (form) {
        form.addEventListener('submit', function () {
            var button = form.querySelector('[data-loading]');
            if (!button) return;
            button.dataset.label = button.innerHTML;
            button.disabled = true;
            button.innerHTML = '<span class="spinner-border spinner-border-sm me-2" aria-hidden="true"></span>' + button.dataset.loading;
        });
    });
    window.addEventListener('pageshow', function () {
        document.querySelectorAll('[data-label]:disabled, #confirmOk:disabled').forEach(function (button) {
            if (button.dataset.label) button.innerHTML = button.dataset.label;
            button.disabled = false;
        });
    });
})();
