from django.urls import path
from . import views

urlpatterns = [
    path("",views.HomePage ,name="home"),
    path("listing/<str:pk>/",views.ListingDetail ,  name="listing-detail"),
    path("listings/",views.ListingsPage,name="listings-page"),
    path("booking/<str:pk>",views.Booking_Page,name="booking")
]
