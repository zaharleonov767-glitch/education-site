from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('subject/<str:subject_name>/', views.subject_detail, name='subject_detail'),
    path('telegram-bot/', views.telegram_bot, name='telegram_bot'),
]