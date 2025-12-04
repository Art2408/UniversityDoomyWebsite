from django.urls import path

from . import views

urlpatterns = [
    path("signup",views.SignUp ,name="signup"),
    path("signin",views.SignIn ,name="signin"),
    path("logout",views.LogOut , name="logout"),
    path("student-registration",views.StudentRegisteration , name="student-registration"),
    path("landowner-registration",views.LandOnerRegisteration ,name="landowner-registration"),

    path("profile",views.ProfilePage ,name="profile"),
    path("LandOwner",views.LandOwnerProfile,name="land-profile"),
    path("create/listing",views.CreateListing,name="create-listing")
]
