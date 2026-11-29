from django.db.models import Prefetch
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Post, Comment


class PostAnalysisAPIView(APIView):

    def get(self, request):
        posts = (
            Post.objects
            .select_related('author')
            .prefetch_related(
                Prefetch(
                    'comments',
                    queryset=Comment.objects.select_related('author')
                )
            )
        )

        result = []

        for post in posts:
            comments = [
                {
                    'text': comment.text,
                    'author': comment.author.username
                }
                for comment in post.comments.all()
            ]

            result.append({
                'title': post.title,
                'author': post.author.username,
                'comments_count': len(comments),
                'comments': comments
            })

        return Response(result)