from django.urls import path
from home.views import studentlist,add_fake_data,create_student,create_form_student,update_student,delete_student

urlpatterns = [
    path('',studentlist),
    path('create',create_student),
    path('create-form',create_form_student),
    path('update/<int:id>',update_student),
    path('delete/<int:id>',delete_student),
    path('fake-data',add_fake_data),
    
]