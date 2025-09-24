from rest_framework import serializers
from .models import Question, Answer

class AnswerSerializer(serializers.ModelSerializer):
    upvoted = serializers.SerializerMethodField()

    class Meta:
        model = Answer
        fields = ['id', 'question', 'content', 'upvote_count', 'created_at', 'updated_at', 'upvoted']

    def get_upvoted(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.upvotes.filter(user=request.user, status=True).exists()
        return False

class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)
    answer_count = serializers.IntegerField(source='answers.count', read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'title', 'content', 'answer_count', 'created_at', 'updated_at', 'answers']
        read_only_fields = ['created_at', 'updated_at', 'answer_count']
