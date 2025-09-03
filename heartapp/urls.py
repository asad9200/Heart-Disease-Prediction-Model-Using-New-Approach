from django.urls import path, include
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('feedback/', views.feedback, name='feedback'),
    path('homes/', views.homes, name='homes'),

    path('input/', views.input, name='input'),
    path('result/', views.result, name='result'),
    path('aboutus/', views.aboutus, name='about'),
    path('research/', views.research, name='research'),
    path('download/', views.download_research_paper, name='download_paper'),

]