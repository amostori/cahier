from django.test import TestCase
from django.urls import reverse

from .models import Sentence


class SentenceViewTests(TestCase):
    def test_add_and_delete(self):
        self.client.post(reverse("index"), {"french": "Bonjour", "meaning": "Hello"})
        sentence = Sentence.objects.get()
        self.assertContains(self.client.get("/?practise=1"), "Show meaning")
        self.client.post(reverse("delete", args=[sentence.pk]))
        self.assertFalse(Sentence.objects.exists())

    def test_french_is_required(self):
        self.client.post(reverse("index"), {"french": "", "meaning": "Hello"})
        self.assertFalse(Sentence.objects.exists())
