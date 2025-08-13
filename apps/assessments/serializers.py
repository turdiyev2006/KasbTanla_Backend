from rest_framework import serializers
from .models import Question, Result, Answer
from core.utils import CATEGORIES, rank_careers
from apps.careers.models import Career

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ["id","text","category","weight"]

class AnswerInputSerializer(serializers.Serializer):
    question = serializers.IntegerField()
    score = serializers.IntegerField(min_value=1, max_value=5)

class RecommendationSerializer(serializers.Serializer):
    similarity = serializers.FloatField()
    career = serializers.DictField()

class ResultSerializer(serializers.ModelSerializer):
    answers = AnswerInputSerializer(many=True, write_only=True)
    recommendations = RecommendationSerializer(many=True, read_only=True)

    class Meta:
        model = Result
        fields = ["id","scores","total","created_at","answers","recommendations"]

    def create(self, validated_data):
        user = self.context["request"].user
        answers_data = validated_data.pop("answers")
        # Compute scores per category
        from collections import defaultdict
        sums = defaultdict(float)
        weights = defaultdict(float)
        qs = {q.id: q for q in Question.objects.all()}
        for item in answers_data:
            q = qs.get(item["question"])
            if not q: 
                continue
            w = q.weight or 1.0
            sums[q.category] += item["score"] * w
            weights[q.category] += w
        scores = {}
        total = 0.0
        for cat in CATEGORIES:
            if weights[cat]:
                scores[cat] = round(sums[cat]/weights[cat], 2)
                total += scores[cat]
            else:
                scores[cat] = 0.0
        total = round(total, 2)

        result = Result.objects.create(user=user, scores=scores, total=total)
        # store answers
        for item in answers_data:
            if item["question"] in qs:
                Answer.objects.create(result=result, question=qs[item["question"]], score=item["score"])

        # AI ranking
        user_vec = [scores[c] for c in CATEGORIES]
        ranked = rank_careers(user_vec, Career.objects.all())
        recs = []
        for sim, c in ranked[:10]:
            recs.append({
                "similarity": round(float(sim), 4),
                "career": {
                    "id": c.id, "name": c.name, "description": c.description,
                    "required_skills": c.required_skills, "avg_salary": c.avg_salary,
                    "study_duration_years": c.study_duration_years, "market_demand": c.market_demand
                }
            })
        # pass to view via context
        self._recommendations = recs
        return result

    def to_representation(self, instance):
        data = super().to_representation(instance)
        # attach recommendations if available via serializer state
        if hasattr(self, "_recommendations"):
            data["recommendations"] = self._recommendations
        return data
