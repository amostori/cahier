from django.db import models


class Sentence(models.Model):
    french = models.CharField(max_length=500)
    meaning = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.french
