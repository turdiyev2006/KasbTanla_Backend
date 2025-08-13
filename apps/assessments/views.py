from rest_framework import viewsets, permissions, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import HttpResponse
from .models import Question, Result
from .serializers import QuestionSerializer, ResultSerializer
from apps.careers.serializers import CareerSerializer
from apps.careers.models import Career
from core.pdf import build_result_pdf

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all().order_by("id")
    serializer_class = QuestionSerializer
    permission_classes = [IsAdminOrReadOnly]

class ResultViewSet(viewsets.GenericViewSet, mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    serializer_class = ResultSerializer
    permission_classes = [permissions.IsAuthenticated]

    #def get_queryset(self):
        #return Result.objects.filter(user=self.request.user).order_by("-created_at")
    
    def get_queryset(self):
    # Swagger ochilganda ishlashi uchun
       if getattr(self, 'swagger_fake_view', False):
           return Result.objects.none()

       if self.request.user.is_authenticated:
           return Result.objects.filter(user=self.request.user).order_by("-created_at")
       return Result.objects.none()



    @action(detail=True, methods=["get"])
    def report(self, request, pk=None):
        result = self.get_object()
        # Build recommendations again for PDF context
        scores = result.scores or {}
        from core.utils import CATEGORIES, rank_careers
        user_vec = [scores.get(c,0) for c in CATEGORIES]
        ranked = rank_careers(user_vec, Career.objects.all())
        recs = []
        for sim, c in ranked[:10]:
            recs.append({"similarity": float(sim), "career": {"name": c.name}})
        pdf_bytes = build_result_pdf(result, recs)
        resp = HttpResponse(pdf_bytes, content_type="application/pdf")
        resp["Content-Disposition"] = f'attachment; filename="result_{result.id}.pdf"'
        return resp
