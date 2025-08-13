from rest_framework.routers import DefaultRouter
from .views import QuestionViewSet, ResultViewSet
router = DefaultRouter()
router.register(r"questions", QuestionViewSet, basename="question")
router.register(r"results", ResultViewSet, basename="result")
urlpatterns = router.urls
