# Installation Guide Uv
pip install uv

# Uv Version Check
uv --version

-> Uv means an extremely fast Python package manager and resolver written in Rust by Astral.

##########
uv init .
uv sync    - create .venv file
uv add django  -to install django
django-admin startproject main .  -main . create just one main project 



# SuperUser setup
py manage.py createsuperuser

# To create app
py manage.py startapp home


# models = main part: table names,attributes
# admin.py = what to show nd what not to show in admin panel

# migrations
Stores database change history

# 📄 models.py
Defines database tables

# 📄 views.py
Contains business logic
Handles request → returns response

#### ORM Basis
Models.objects.all(): Retrieve all objects from model
Models.objects.filter(): Retrieve objects that match the given filter criteria
Models.objects.get(): Returns single data only from model, does not support multiple results or empty results.
Models.objects.values(): return only the  field values from model
Models.objects.count(): Return the count of objects in the module.
 
### Shell for creating data 
-> Student.objects.create(name="Gita",address="Simra",label="JS") 


##### To install faker
-> uv add faker

