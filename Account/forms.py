from django import forms
from Index.models import Accommodation

class CreateForm (forms.ModelForm):
    class Meta:
        model = Accommodation
        fields = [
            "title","cartegory","description","num_beds","num_students","price","township","location","school"
            ]
        
        widgets = {
            "title" : forms.TextInput(attrs={"class":"input"}),
            "cartegory" : forms.Select(attrs={"class":"input"}),
            "description" : forms.Textarea(attrs={"class":"textarea"}),
            "num_beds" : forms.TextInput(attrs={"class":"input"}),
            "num_students" : forms.TextInput(attrs={"class":"input"}),
            "price" : forms.NumberInput(attrs={"class":"input"}),
            "township" : forms.TextInput(attrs={"class":"input"}),
            "location" : forms.TextInput(attrs={"class":"input"}),
            "school" : forms.Select(attrs={"class":"input"}),
        }