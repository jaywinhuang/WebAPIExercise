from django.db import models

class Question(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    id = models.AutoField(primary_key=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Answer to: {self.question.title}"[:50]

    @property
    def upvote_count(self):
        return self.upvotes.filter(status=True).count()

class Upvote(models.Model):
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE, related_name='upvotes')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='upvotes')
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Upvote for answer: {self.answer.id}, status: {self.status}"
