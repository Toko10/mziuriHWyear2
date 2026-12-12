from django.db.models import F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Coach, Session


def json_page(data):
    return JsonResponse(data, json_dumps_params={"ensure_ascii": False})


# 1. ყველა ვარჯიში, ფილტრებით: ?intensity=high&q=ing
def session_list(request):
    sessions = Session.objects.all()
    intensity = request.GET.get("intensity")
    q = request.GET.get("q")

    if intensity:
        sessions = sessions.filter(intensity=intensity)
    if q:
        sessions = sessions.filter(name__icontains=q)

    names = [s.name for s in sessions]
    return json_page({"count": len(names), "sessions": names})


# 2. ერთი ვარჯიში slug-ით
def session_detail(request, slug):
    session = get_object_or_404(Session.objects.select_related("coach"), slug=slug)
    return json_page({
        "name": session.name,
        "coach": session.coach.name,
        "intensity": session.get_intensity_display(),
        "price": session.price,
        "free_places": session.capacity - session.booked,
    })


# 3. ღია ცის ქვეშ ან 30 ლარზე იაფი, high-ის გარეშე
def outdoor_or_cheap(request):
    sessions = Session.objects.filter(
        Q(is_outdoor=True) | Q(price__lt=30)
    ).exclude(intensity="high")
    return json_page({"sessions": [s.name for s in sessions]})


# 4. შევსებული ვარჯიშები
def full_sessions(request):
    sessions = Session.objects.filter(booked__gte=F("capacity"))
    return json_page({"sessions": [s.name for s in sessions]})


# 5. სამი ყველაზე შემოსავლიანი
def top_revenue(request):
    sessions = (
        Session.objects
        .annotate(revenue=F("price") * F("booked"))
        .order_by("-revenue")[:3]
    )
    data = [{"name": s.name, "revenue": s.revenue} for s in sessions]
    return json_page({"sessions": data})


# 6. მწვრთნელი და მისი ვარჯიშები
def coach_detail(request, slug):
    coach = get_object_or_404(Coach, slug=slug)
    names = [s.name for s in coach.sessions.order_by("start_date")]
    return json_page({
        "name": coach.name,
        "experience_years": coach.experience_years,
        "session_count": len(names),
        "sessions": names,
    })


# 7. შემოდგომა 2027, თავისუფალი ადგილებით
def autumn_2027(request):
    sessions = (
        Session.objects
        .filter(start_date__range=("2027-09-01", "2027-11-30"), booked__lt=F("capacity"))
        .annotate(free_places=F("capacity") - F("booked"))
        .order_by("start_date")
    )
    data = [
        {"name": s.name, "start_date": str(s.start_date), "free_places": s.free_places}
        for s in sessions
    ]
    return json_page({"sessions": data})