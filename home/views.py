from django.shortcuts import redirect, render
from django.http import HttpResponse,JsonResponse

from home.forms import StudentForm
from home.models import Student,Grade
from faker import Faker
# Create your views here.
def home(request):
    print("thi is home function")
    return HttpResponse("Hello I am home")


def homedata(request):
    data={
        'name':'Ram',
        'address':'Kathmandu',
    }
    return JsonResponse(data)

def homepage(request):
    context={
        "user":request.user
    }
    return render(request,'index.html',context) 


def studentlist(request):
    data=Student.objects.all()
    context={
        "student":data
    }
    return render(request,'student/list.html',context)

def create_student(request):
    return render(request,'student/create.html')


def create_form_student(request): 
    form=StudentForm() #create an instance of the form to be rendered in the template
    if request.method=="POST": #check if the form is submitted via POST method
        form=StudentForm(data=request.POST) #bind the form with the submitted data
        if form.is_valid():
            form.save()
            return redirect('/student')
    context={
        "form":form
    }

    return render(request,'student/create_form.html',context)


def add_fake_data(request):
    Fake=Faker()
    for i in range(1,10):
        Student.objects.create(
            name=Fake.name(),
            address=Fake.address(),
            label=Fake.city()
        )
    return HttpResponse("Fake data added successfully")


def update_student(request,id):
    data=Student.objects.get(id=id) #fetch the existing student data based on the provided id
    form=StudentForm(instance=data) #pre-populate the form with existing data
    if request.method=="POST":
        form=StudentForm(data=request.POST,instance=data) #bind the form with the submitted data and existing instance for update and If instance=data is not provided, it will create a new record instead of updating the existing one.
        if form.is_valid():
            form.save()
            return redirect('/student')
    context={
        "form":form
    }
    return render(request,'student/edit.html',context)

def delete_student(request,id):
    data=Student.objects.get(id=id) #fetch the existing student data based on the provided id
    data.delete() #delete the fetched student record from the database
    return redirect('/student') #redirect to the student list page after deletion