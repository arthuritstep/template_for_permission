from django.urls import path
from .views import PostAnalysisAPIView

urlpatterns = [
    path(
        'posts/analysis/',
        PostAnalysisAPIView.as_view(),
        name='posts-analysis'
    ),
]