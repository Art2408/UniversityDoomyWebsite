from django.shortcuts import render , redirect
from django.views.generic import ListView
from .models import Accommodation , Booking ,Booking_History
from School.models import School
from Account.models import Student

from django.contrib.auth.decorators import login_required
from django.db.models import Q



# class HomePage(ListView):
#     template_name = "./pages/HomePage.html"

def HomePage(request):

    
    
    if request.user.is_authenticated:
        active_user = request.user
        student = Student.objects.get(user = active_user)
        if student is not None:
            listings = Accommodation.objects.filter(school=student.school)

    else:
        listings = Accommodation.objects.all() 
        print("user is none")

    schools = School.objects.all()
    context = {
        "listings":listings,
        "schools":schools
    }
    return render(request , "./pages/HomePage.html" ,context)


def ListingDetail(request ,pk):
    listing = Accommodation.objects.get(id=pk)
    listings = Accommodation.objects.filter(landowner=listing.landowner).exclude(id=pk)

    context={
        "listing":listing,
        "listings":listings
    }

    return render(request , "./pages/ListingDetail.html" , context)

def ListingsPage(request):
    query = request.GET.get("query")
    if query:
        listings = Accommodation.objects.filter(Q(title__icontains=query)|Q(description__icontains=query))

    listings = Accommodation.objects.all()
    context = {
        "listings":listings
    }
    return render(request ,"./pages/ListingsPage.html",context)

@login_required(login_url="signin")
def Booking_Page(request,pk):
    listing = Accommodation.objects.get(id = pk)
    context = {
        "listing":listing
    }

    student = Student.objects.get(user = request.user)
    
    if request.method == "POST":
        booking = Booking.objects.filter(student = student)

        if booking:
            print("you have booked already")

        else:
            booking_date = request.POST.get("booking-date")
            expire_date = request.POST.get("expire-date")

            book = Booking.objects.create(
                accommodation = listing,
                student = student,
                booking_date = booking_date,
                expire_date = expire_date
            )

            if book:
                history = Booking_History.objects.create(
                    student = student,
                    accommodation = listing
                )
                listing.num_students -= 1
                listing.save()
                
                print(history)
            print(book)
            return redirect("profile")
        
    return render(request,"./pages/booking-page.html",context)