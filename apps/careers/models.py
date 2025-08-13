from django.db import models

class Career(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    required_skills = models.TextField(blank=True)
    avg_salary = models.CharField(max_length=100, blank=True)
    study_duration_years = models.PositiveIntegerField(default=4)
    market_demand = models.PositiveIntegerField(default=3)  # 1..5

    # AI vectors
    vec_matematika = models.FloatField(default=0)
    vec_mantiq = models.FloatField(default=0)
    vec_ijod = models.FloatField(default=0)
    vec_muloqot = models.FloatField(default=0)
    vec_liderlik = models.FloatField(default=0)

    def __str__(self):
        return self.name
