from django.urls import path

from . import views

app_name = 'sessions'

urlpatterns = [
    path('', views.index, name='index'),
]
