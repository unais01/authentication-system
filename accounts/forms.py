from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)

from .models import User


FIELD_ATTRS = {
    'first_name': {'autocomplete': 'given-name'},
    'last_name': {'autocomplete': 'family-name'},
    'email': {'autocomplete': 'email'},
    'phone': {'autocomplete': 'tel', 'placeholder': '+919876543210'},
}


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = 'form-check-input'
            elif isinstance(field.widget, forms.RadioSelect):
                css_class = 'btn-check'
            elif isinstance(field.widget, forms.Select):
                css_class = 'form-select'
            else:
                css_class = 'form-control'
            field.widget.attrs.setdefault('class', css_class)
        for name, attrs in FIELD_ATTRS.items():
            if name in self.fields:
                self.fields[name].widget.attrs.update(attrs)
        if 'phone' in self.fields:
            self.fields['phone'].widget.input_type = 'tel'


class RegisterForm(BootstrapFormMixin, UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True


class ProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'phone')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True


class UserCreateForm(RegisterForm):
    class Meta(RegisterForm.Meta):
        fields = RegisterForm.Meta.fields + ('phone', 'role')
        widgets = {'role': forms.RadioSelect}


class UserUpdateForm(ProfileForm):
    class Meta(ProfileForm.Meta):
        fields = ('email',) + ProfileForm.Meta.fields + ('role',)
        widgets = {'role': forms.RadioSelect}


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        username = self.fields['username'].widget
        username.input_type = 'email'
        username.attrs['autocomplete'] = 'username'

    def clean_username(self):
        return self.cleaned_data['username'].lower()


class ChangePasswordForm(BootstrapFormMixin, PasswordChangeForm):
    pass


class PasswordResetRequestForm(BootstrapFormMixin, PasswordResetForm):
    pass


class SetNewPasswordForm(BootstrapFormMixin, SetPasswordForm):
    pass
