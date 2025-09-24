from django.http import Http404
from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Question, Answer, Upvote
from .serializers import (
    QuestionSerializer, AnswerSerializer,
)


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all().order_by('-created_at')
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    serializer_class = QuestionSerializer


class AnswerViewSet(viewsets.ModelViewSet):
    queryset = Answer.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    serializer_class = AnswerSerializer

    def get_queryset(self):
        """
        Filter answers by question_id from URL or query parameters
        """
        queryset = super().get_queryset()
        question_id = self.kwargs.get('question_id') or self.request.query_params.get('question_id')
        if question_id:
            queryset = queryset.filter(question_id=question_id)
        return queryset

    def get_object(self):
        """
        Support nested and non-nested routes. For nested: /questions/<question_id>/answers/<answer_id>/
        """
        queryset = self.filter_queryset(self.get_queryset())
        pk = self.kwargs.get('answer_id') or self.kwargs.get('pk')
        obj = get_object_or_404(queryset, pk=pk)
        question_id = self.kwargs.get('question_id')
        if question_id and obj.question_id != int(question_id):
            raise Http404("No Answer matches the given query.")
        return obj

    def create(self, request, *args, **kwargs):
        """
        Create answer under a question. If nested, auto-attach question from URL.
        """
        data = request.data.copy()
        question_id = kwargs.get('question_id')
        if question_id and not data.get('question'):
            data['question'] = question_id
        serializer = self.get_serializer(data=data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def upvote(self, request):
        answer = self.get_object()
        user = request.user

        upvote, created = Upvote.objects.get_or_create(
            answer=answer,
            user=user,
            defaults={'status': True}
        )
        if not created:
            upvote.status = not upvote.status
            upvote.save()

        # upvote_count is a property now; just return the refreshed answer
        serializer = self.get_serializer(answer, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
