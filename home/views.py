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
    form=StudentForm()
    if request.method=="POST":
        form=StudentForm(data=request.POST)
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