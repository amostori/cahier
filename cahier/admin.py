from django.contrib import admin

from .models import Sentence


@admin.register(Sentence)
class SentenceAdmin(admin.ModelAdmin):
    list_display = ("french", "meaning", "created_at")
    search_fields = ("french", "meaning")
