from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'questions', views.QuestionViewSet, basename='question')

urlpatterns = [
    # Nested answers under questions (explicit, simple paths)
    path(
        'questions/<int:question_id>/answers/',
        views.AnswerViewSet.as_view({'get': 'list', 'post': 'create'}),
        name='question-answers'
    ),
    path(
        'questions/<int:question_id>/answers/<int:answer_id>/',
        views.AnswerViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
        name='question-answer-detail'
    ),
    path(
        'questions/<int:question_id>/answers/<int:answer_id>/upvote/',
        views.AnswerViewSet.as_view({'post': 'upvote'}),
        name='answer-upvote'
    ),

    # Router for questions
    path('', include(router.urls)),

    # Auth
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
]
