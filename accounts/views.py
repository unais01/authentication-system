from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView, TemplateView, UpdateView

from .forms import (
    ChangePasswordForm,
    ProfileForm,
    RegisterForm,
    UserCreateForm,
    UserUpdateForm,
)
from .mixins import RoleRequiredMixin
from .models import Role, User


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Account created. You can now log in.')
        return super().form_valid(form)


class ChangePasswordView(SuccessMessageMixin, PasswordChangeView):
    form_class = ChangePasswordForm
    template_name = 'accounts/password_change.html'
    success_url = reverse_lazy('accounts:password_change')
    success_message = 'Your password has been changed.'


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'


class ProfileUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    form_class = ProfileForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('accounts:profile')
    success_message = 'Your profile has been updated.'

    def get_object(self):
        return self.request.user


class UserListView(RoleRequiredMixin, ListView):
    model = User
    template_name = 'accounts/user_list.html'
    context_object_name = 'users'
    paginate_by = 10
    allowed_roles = [Role.ADMIN]

    def get_queryset(self):
        queryset = User.objects.order_by('email')
        query = self.request.GET.get('q', '').strip()
        if query:
            queryset = queryset.filter(
                Q(email__icontains=query)
                | Q(first_name__icontains=query)
                | Q(last_name__icontains=query)
            )
        status = self.request.GET.get('status')
        if status in ('active', 'inactive'):
            queryset = queryset.filter(is_active=status == 'active')
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '').strip()
        context['status'] = self.request.GET.get('status', '')
        return context


class UserCreateView(RoleRequiredMixin, SuccessMessageMixin, CreateView):
    form_class = UserCreateForm
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('accounts:user_list')
    success_message = 'User created.'
    allowed_roles = [Role.ADMIN]


class UserUpdateView(RoleRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'accounts/user_form.html'
    context_object_name = 'target_user'
    success_url = reverse_lazy('accounts:user_list')
    success_message = 'User updated.'
    allowed_roles = [Role.ADMIN]

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        if self.object == self.request.user:
            form.fields['role'].disabled = True
            form.fields['role'].help_text = 'You cannot change your own role.'
        return form


class UserToggleActiveView(RoleRequiredMixin, View):
    allowed_roles = [Role.ADMIN]

    def post(self, request, pk):
        target_user = get_object_or_404(User, pk=pk)
        if target_user == request.user:
            messages.error(request, 'You cannot deactivate your own account.')
        else:
            target_user.is_active = not target_user.is_active
            target_user.save(update_fields=['is_active'])
            status = 'activated' if target_user.is_active else 'deactivated'
            messages.success(request, f'{target_user.email} has been {status}.')
        return redirect('accounts:user_list')
