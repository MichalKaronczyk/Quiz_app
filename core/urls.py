from django.urls import path
from . import views

urlpatterns = [
    path('quiz/<int:quiz_id>/', views.quiz_view, name='quiz_view'),
    path('quiz/success/', views.quiz_success, name='quiz_success'),
]
