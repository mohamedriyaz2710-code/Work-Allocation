"""
URL configuration for work_allocation project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Dashboard import views as dashboard_views
from Manager import views as manager_views
from Employee import views as employee_views
from Task import views as task_views
from Login import views as login_views

urlpatterns = [
    path('', dashboard_views.index),
    path('login', login_views.index),
    path('logout', login_views.logout),
    path('manager', manager_views.index),
    path('manager/add', manager_views.add),
    path('manager/edit/<int:id>', manager_views.edit),
    path('manager/delete/<int:id>', manager_views.delete),
    path('employee', employee_views.index),
    path('employee/add', employee_views.add),
    path('employee/edit/<int:id>', employee_views.edit),
    path('employee/delete/<int:id>', employee_views.delete),
    path('task', task_views.index),
    path('task/employee/<int:id>', task_views.emp_index),
    path('task/add', task_views.add),
    path('task/edit/<int:id>', task_views.edit),
    path('task/delete/<int:id>', task_views.delete),
]
