from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=150, blank=True)
    website = models.URLField(blank=True)
    programs = models.CharField(max_length=250, blank=True)
    def __str__(self):
        return self.name
