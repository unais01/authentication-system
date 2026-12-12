from django.urls import path

from . import views

app_name = 'dashboard'

urlpatterns = [
    path('employee/', views.EmployeeDashboardView.as_view(), name='employee'),
    path('manager/', views.ManagerDashboardView.as_view(), name='manager'),
    path('admin/', views.AdminDashboardView.as_view(), name='admin'),
]
