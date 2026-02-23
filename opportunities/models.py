from django.db import models


class Opportunity(models.Model):
    title = models.CharField(max_length=500)
    description = models.TextField()
    university = models.CharField(max_length=200, null=True, blank=True)
    domain = models.CharField(max_length=200)
    link = models.URLField(unique=True)
    posted_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title