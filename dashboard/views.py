from django.db.models import Count, Q
from django.views.generic import TemplateView

from accounts.mixins import RoleRequiredMixin
from accounts.models import Role, User


class EmployeeDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/employee.html'
    allowed_roles = [Role.ADMIN, Role.MANAGER, Role.EMPLOYEE]


class ManagerDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/manager.html'
    allowed_roles = [Role.ADMIN, Role.MANAGER]


class AdminDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/admin.html'
    allowed_roles = [Role.ADMIN]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        stats = User.objects.aggregate(
            total=Count('pk'),
            active=Count('pk', filter=Q(is_active=True)),
            **{role: Count('pk', filter=Q(role=role)) for role in Role.values},
        )
        stats['inactive'] = stats['total'] - stats['active']
        context['stats'] = stats
        context['role_counts'] = [(role, role.label, stats[role]) for role in Role]
        return context
