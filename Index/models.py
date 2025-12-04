from django.db import models
import uuid
from Account.models import LandOwner
from School.models import School
from Account.models import CustomUser,Student

class Accommodation(models.Model):

    TypeChoices = (
        ("hostel","Hostel"),
        ("bedsitter","Bedsitter"),
        ("boys-quarter" ,"Boys Quarter")
    )
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    landowner = models.ForeignKey(LandOwner, related_name="owner", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    cartegory = models.CharField( choices=TypeChoices, max_length=50)
    num_beds = models.IntegerField(null=True ,blank=True)
    num_students = models.IntegerField(null=True ,blank=True)
    price = models.DecimalField( max_digits=10, decimal_places=2 ,null=True ,blank=True)
    township = models.CharField(max_length=255)
    location = models.TextField()
    school = models.ManyToManyField(School, related_name = "listing_school" ,blank=True )
    


    def __str__(self):
        return self.title
    
class Accommodation_Images(models.Model):
    accommodation = models.ForeignKey(Accommodation, related_name="accommodation", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="accommodation/images/" )

class Booking(models.Model):
    accommodation = models.ForeignKey(Accommodation, related_name="accommodation_booking", on_delete=models.CASCADE)
    student = models.OneToOneField(Student, related_name="booking_user", on_delete=models.CASCADE)
    status = models.BooleanField(default=False)
    created_at = models.DateTimeField(  auto_now_add=True)
    booking_date = models.DateField(null=True ,blank=True)
    expire_date = models.DateField(null=True ,blank=True)

    def __str__(self):
        return self.student.user.username

class Booking_History(models.Model):
    accommodation = models.ForeignKey(Accommodation, related_name="accommodation_history", on_delete=models.CASCADE)
    created_at = models.DateTimeField(  auto_now_add=True)
    student = models.ForeignKey(Student, related_name="history_user", on_delete=models.CASCADE,null=True ,blank=True)

    def __str__(self):
        return self.student.user.username
    
    class Meta:
        ordering = ["-created_at"]
