from django.shortcuts import render
from .models import School , School_Area
from Index.models import Accommodation

def School_Details(request,pk):
    school = School.objects.get(id = pk)
    areas = School_Area.objects.filter(school=school)
    listings = Accommodation.objects.filter(school = school)
    context = {
        "school":school,
        "areas":areas,
        "listings":listings
    }
    return render(request,"./pages/SchoolDetails.html" , context)

def School_Page(request):
    schools = School.objects.all()

    context ={
        "schools":schools
    }
    return render(request,"./pages/SchoolPage.html",context)
