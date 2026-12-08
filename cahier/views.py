from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import SentenceForm
from .models import Sentence


def index(request):
    form = SentenceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("index")

    return render(request, "cahier/index.html", {
        "form": form,
        "sentences": Sentence.objects.all(),
        "practise": request.GET.get("practise") == "1",
    })


@require_POST
def delete(request, pk):
    get_object_or_404(Sentence, pk=pk).delete()
    return redirect("index")
