from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.inicio, name='inicio'),
    path('pacientes/', views.lista_pacientes, name='lista_pacientes'),
    path('pacientes/nuevo/', views.crear_paciente, name='crear_paciente'),
    path('pacientes/editar/<int:pk>/', views.editar_paciente, name='editar_paciente'),
    path('pacientes/eliminar/<int:pk>/', views.eliminar_paciente, name='eliminar_paciente'),
    path('citas/', views.lista_citas, name='lista_citas'),
    path('citas/nueva/', views.crear_cita, name='crear_cita'),
    path('citas/editar/<int:pk>/', views.editar_cita, name='editar_cita'),
    path('citas/eliminar/<int:pk>/', views.eliminar_cita, name='eliminar_cita'),
    path('especialistas/', views.lista_especialistas, name='lista_especialistas'),
    path('historial/', views.lista_historial, name='lista_historial'),
    path('historial/nuevo/', views.crear_historial, name='crear_historial'),
    path('seguimientos/', views.lista_seguimientos, name='lista_seguimientos'),
    path('seguimientos/nuevo/', views.crear_seguimiento, name='crear_seguimiento'),
]