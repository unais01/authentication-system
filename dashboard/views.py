from django.views.generic import TemplateView

from accounts.mixins import RoleRequiredMixin
from accounts.models import Role


class EmployeeDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/employee.html'
    allowed_roles = [Role.ADMIN, Role.MANAGER, Role.EMPLOYEE]


class ManagerDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/manager.html'
    allowed_roles = [Role.ADMIN, Role.MANAGER]


class AdminDashboardView(RoleRequiredMixin, TemplateView):
    template_name = 'dashboard/admin.html'
    allowed_roles = [Role.ADMIN]
