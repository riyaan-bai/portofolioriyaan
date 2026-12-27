from django.shortcuts import render
from django.utils import timezone

from . import data


def index(request):
    return render(
        request,
        "portfolio/index.html",
        {
            "profile": data.profile,
            "experiences": data.experiences,
            "projects": data.projects,
            "year": timezone.localdate().year,
        },
    )
