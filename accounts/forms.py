from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)

from .models import User


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = 'form-check-input'
            elif isinstance(field.widget, forms.Select):
                css_class = 'form-select'
            else:
                css_class = 'form-control'
            field.widget.attrs.setdefault('class', css_class)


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


class UserUpdateForm(ProfileForm):
    class Meta(ProfileForm.Meta):
        fields = ('email',) + ProfileForm.Meta.fields + ('role',)


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    def clean_username(self):
        return self.cleaned_data['username'].lower()


class ChangePasswordForm(BootstrapFormMixin, PasswordChangeForm):
    pass


class PasswordResetRequestForm(BootstrapFormMixin, PasswordResetForm):
    pass


class SetNewPasswordForm(BootstrapFormMixin, SetPasswordForm):
    pass
