from django.db import models
import uuid

class School(models.Model):
    id = models.UUIDField(primary_key=True ,default=uuid.uuid4 , editable=False)
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="school/logo/" , null=True , blank=True)
    short_name = models.CharField( max_length=100)
    district = models.CharField( max_length=100)
    location = models.TextField()

    def __str__(self):
        return self.name
    

class School_Area(models.Model):
    school = models.ForeignKey(School,related_name="school_area", on_delete=models.CASCADE)
    area = models.CharField( max_length=50)

    def __str__(self):
        return self.school.name