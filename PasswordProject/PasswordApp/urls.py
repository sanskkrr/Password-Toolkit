from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('check/', views.check_password, name='check_password'),
    path('generate/', views.suggest_password, name='suggest_password'),
]
