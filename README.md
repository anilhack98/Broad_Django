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
