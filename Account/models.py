from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from School.models import School


class CustomUser (AbstractUser):
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    email = models.EmailField( max_length=254 , unique=True)
    profile = models.ImageField(upload_to="user/profile",  null=True , blank = True)
    username = models.CharField( max_length=50)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.username



class Student(models.Model):

    Gender_Choices = (
        ("male","Male"),
        ("female" ,"Female")
    )

    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    user = models.OneToOneField("CustomUser", related_name="student", on_delete=models.CASCADE)
    phone = models.CharField( max_length=13, null=True,blank=True)
    gender = models.CharField(choices=Gender_Choices, max_length=50)
    student_id = models.CharField(max_length=50 , null=True,blank=True)
    school = models.ForeignKey(School, related_name="student_school", on_delete=models.CASCADE , null=True, blank=True)

    def __str__(self):
        return self.user.username

class LandOwner(models.Model):
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    landowner = models.OneToOneField("CustomUser", related_name="landowner", on_delete=models.CASCADE)
    phone = models.CharField(max_length=15 , null=True, blank=True)

    def __str__(self):
        return self.landowner.username

class District(models.Model):
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    landowner = models.ForeignKey(LandOwner, related_name="owner_location", on_delete=models.CASCADE)
    district = models.CharField(max_length=15 , null=True, blank=True)
    location = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.landowner.landowner.username
