from django.contrib import admin

from .models import LandOwner , Student,CustomUser

admin.site.register(LandOwner)
admin.site.register(CustomUser)
admin.site.register(Student)
