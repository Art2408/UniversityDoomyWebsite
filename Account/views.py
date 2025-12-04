from django.shortcuts import render ,redirect
from django.contrib.auth import login , authenticate ,logout
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from Account.models import LandOwner , Student ,District
from School.models import School
from Index.models import Booking , Booking_History ,Accommodation

from .forms import CreateForm

def SignUp(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password1 = request.POST.get("password1")
        if password == password1:
            user = authenticate(request , username=email,password=password)
            if user == None:
                user = CustomUser.objects.create(
                    username = username,
                    email = email
                )
                user.set_password(password)
                user.save()
                login(request , user)
                return redirect("home")

            else:
                print("user is already exist")

        else:
            print("passwords does not match")
        

    return render(request , "auth/SignUp.html")

def SignIn(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        check_user = CustomUser.objects.filter(email=email)
        print(check_user)
        if check_user:
            user = authenticate(request , username=email,password=password)
            if user:
                login(request , user)
                return redirect("home")
            else:   
                print("wrong password")
        else:
            print("no user found")

    return render(request ,"auth/SignIn.html")

def LogOut(request):
    logout(request)
    return redirect("home")


@login_required(login_url="signin")
def StudentRegisteration(request):
    school_choice = School.objects.all()
    if request.method == "POST":
        phone = request.POST.get("phone")
        student_id = request.POST.get("student")
        gender = request.POST.get("gender")
        school_id = request.POST.get("school")

        school = School.objects.get(id=school_id)

        student = Student.objects.create(
            phone = phone,
            user = request.user,
            student_id = student_id,
            gender = gender,
            school = school
        )
        print(student)
        return redirect("profile")

    return render(request ,"auth/StudentRegistration.html" ,{"school":school_choice})


@login_required(login_url="signin")
def LandOnerRegisteration(request):
    if request.method == "POST":
        location = request.POST.get("location")
        phone = request.POST.get("phone")
        district = request.POST.get("district")

        landOwner = LandOwner.objects.create(
            landowner =  request.user,
            phone = phone
        )

        if landOwner is not None:
            District.objects.create(
                landowner = landOwner,
                district =district,
                location = location
            )
            return redirect("land-profile")


        
    return render(request ,"auth/LandOwnerRegistration.html")

@login_required(login_url="signin")
def ProfilePage(request):
    user = request.user
    
    student = Student.objects.filter(user = user)
    school = School.objects.all()
    if student:
        student = Student.objects.get(user = user)
        booking = Booking.objects.filter(student=student) 
        history = Booking_History.objects.filter(student=student)

        if request.method == "POST":
            if "update" in request.POST:

                phone = request.POST.get("phone")
                gender = request.POST.get("gender")
                school_id = request.POST.get("school")
                name = request.POST.get("name")

                Student.objects.update(
                    phone = phone,
                    gender = gender,
                    school = school_id
                )
            
            elif "unbooking" in request.POST:
                booking = Booking.objects.filter(student=student)
                booking.delete()
                return redirect("profile")


        context = {
            "student":student,
            "booking":booking,
            "school":school,
            "history":history
        }
        return render(request,"./pages/ProfilePage.html" ,context)
    
    else:
        return redirect("student-registration")


@login_required(login_url="signin")
def LandOwnerProfile(request):
    user = request.user
    landOnwer = LandOwner.objects.filter(landowner=user).first()
    
    if landOnwer is not None:
        listings = Accommodation.objects.filter(landowner=landOnwer)
        bookings = Booking_History.objects.filter(accommodation__landowner=landOnwer)
        context = {
            "listings":listings,
            "bookings":bookings
        }   
        return render(request ,"./pages/LandOwnerProfile.html",context)

    else:
        return redirect("landowner-registration")


def CreateListing(request):
    form = CreateForm()
    user = request.user
    landowner = LandOwner.objects.filter(landowner=user).first()
    if request.method == "POST":
        form = CreateForm(request.POST,instance=landowner)
        if form.is_valid():
            form.save()
            return redirect("create-listing")
        else:
            print("failed to create listing")
            
    context = {
        "form":form
    }
    return render(request,"./pages/ListingForm.html",context)

