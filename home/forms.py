from django import forms
from home.models import Student

class StudentForm(forms.ModelForm):
    name=forms.CharField(widget=forms.TextInput(attrs={'placeholder':"Enter name"}))
    class Meta:
        model=Student
        # fields=['name','address','label']
        fields='__all__'
        # exclude=['address']
