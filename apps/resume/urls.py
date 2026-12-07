from django.urls import path

from . import views

app_name = 'resume'

urlpatterns = [
    path('', views.download_cv, name='download'),
    path('view/', views.view_cv, name='view'),
]