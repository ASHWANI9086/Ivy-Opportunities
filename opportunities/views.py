
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Opportunity


@login_required
def home(request):

    user = request.user

    interests = []
    if hasattr(user, 'interests') and user.interests:
        interests = [i.strip().lower() for i in user.interests.split(",")]

    opportunities = Opportunity.objects.all().order_by("-id")

    # Personalized filtering
    if interests:
        opportunities = opportunities.filter(domain__iregex='|'.join(interests))

    return render(request, "home.html", {
        "opportunities": opportunities
    })