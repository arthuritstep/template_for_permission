from django.urls import path
from . import views

urlpatterns = [
    path('analysis/', views.books_analysis, name='books_analysis'),
]