from django.urls import path
from . import views

urlpatterns = [
    path("",views.School_Page,name="school-page"),
    path("school/<str:pk>/",views.School_Details,name="school-details")

]
