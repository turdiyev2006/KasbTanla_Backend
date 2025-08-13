from django.contrib import admin
from .models import Career
@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ("name","market_demand","study_duration_years")
    search_fields = ("name","required_skills")
