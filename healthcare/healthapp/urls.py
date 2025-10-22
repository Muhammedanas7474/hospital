from django.urls import path,include
from . import views
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns = [
    path('',views.index,name='home'),
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view),
    path('user/',views.user_view,name='user'),
    path('adminlogin/',views.admin_view,name='adminlogin'),
    path('doctor/',views.doctor_view,name='doctor'),
    path('pharmacy/',views.pharmacy_view,name='pharmacy'),
    path('adminsignup', views.admin_signup_view,name='adminsignup'),
    path('doctorsignup', views.doctor_signup_view,name='doctorsignup'),
    path('patientsignup', views.patient_signup_view,name='patientsignup'),
    
    path('adminlogin', LoginView.as_view(template_name='adminlogin.html')),
    path('doctorlogin', LoginView.as_view(template_name='doctorlogin.html')),
    path('patientlogin', LoginView.as_view(template_name='patientlogin.html')),
    path('accounts/profile/', views.afterlogin_view,name='afterlogin'),
    path('admin-dashboard/', views.admin_dashboard_view,name='admin-dashboard'),

    path('admin-doctors/', views.admin_view_doctors,name='admin_doctors'),
    path('admin-patient/', views.admin_view_patients,name='admin_patients'),



]