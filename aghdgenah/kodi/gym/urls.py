from django.urls import path

from . import views

urlpatterns = [
    path("sessions/", views.session_list),
    path("sessions/<slug:slug>/", views.session_detail),
    path("outdoor-or-cheap/", views.outdoor_or_cheap),
    path("full/", views.full_sessions),
    path("top-revenue/", views.top_revenue),
    path("coaches/<slug:slug>/", views.coach_detail),
    path("autumn-2027/", views.autumn_2027),
]