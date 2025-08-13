from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ("Matematika","Matematika"),
    ("Mantiq","Mantiq"),
    ("Ijod","Ijod"),
    ("Muloqot","Muloqot"),
    ("Liderlik","Liderlik"),
]

class Question(models.Model):
    text = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    weight = models.FloatField(default=1.0)
    def __str__(self): return f"[{self.category}] {self.text[:40]}"

class Result(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="results")
    scores = models.JSONField(default=dict)  # {category: score}
    total = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

class Answer(models.Model):
    result = models.ForeignKey(Result, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    score = models.PositiveIntegerField()  # 1..5
