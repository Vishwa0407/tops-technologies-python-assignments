from django.urls import path
from . import views
urlpatterns = [
    path('accounts/',views.home),
    path('about/',views.about),
    path('services/',views.services),
    path('contact-us/',views.contactus),
]