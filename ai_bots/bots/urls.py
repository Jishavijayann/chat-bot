from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    

    # AI Bots URLs
    path('study-buddy/', views.study_buddy, name="study_buddy"),
    path('prompt-bot/', views.prompt_bot, name="prompt_bot"),
    path('critic-bot/', views.critic_bot, name="critic_bot"),
]
