from django.contrib import admin
from .models import Question, Result, Answer

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ("id","user","total","created_at")
    readonly_fields = ("scores","total","created_at")
    inlines = [AnswerInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("id","category","text","weight")
    list_filter = ("category",)
    search_fields = ("text",)
