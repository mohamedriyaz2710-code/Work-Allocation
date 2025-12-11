from django.shortcuts import render, redirect
from django.conf import settings
import mysql.connector as sql

def index(request):
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"] 
    )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_employee")
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    con.close()
    return render(request, 'Employee/index.html', {'employees': results})

def add(request):
    if request.method == 'POST':
        FullName = request.POST.get('FullName')
        Department = request.POST.get('Department')
        Email = request.POST.get('Email')
        Password = request.POST.get('Password')
        Phone = request.POST.get('Phone')
        Manager_id = request.POST.get('Manager_id')
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]  # Make sure to use the correct port
        )
        cursor = con.cursor(dictionary=True)
        params = (FullName, Department, Email, Password, Phone, Manager_id)
        cursor.callproc('sp_employee_insert', params)
        con.commit()
        cursor.close()
        con.close()
        return redirect('/employee')
    return render(request, 'Employee/add.html',{"managers":managers()})

def edit(request, id):

    if request.method == 'POST':
        FullName = request.POST.get('FullName')
        Department = request.POST.get('Department')
        Email = request.POST.get('Email')
        Password = request.POST.get('Password')
        Phone = request.POST.get('Phone')
        Manager_id = request.POST.get('Manager_id')
        
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]  # Make sure to use the correct port
        )
        cursor = con.cursor(dictionary=True)
        params = (id, FullName, Department, Email, Password, Phone, Manager_id)
        cursor.callproc('sp_employee_update', params)
        con.commit()
        cursor.close()
        con.close()
        return redirect('/employee')
    
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"]  # Make sure to use the correct port
     )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_employee where Employee_id= %s", (id,))
    result = cursor.fetchone()
    con.commit()
    cursor.close()
    con.close()
    return render(request, 'Employee/edit.html' ,{'employee': result, "managers":managers()})

def delete(request,id):
    db = settings.DATABASES['mysql']
    con = sql.connect(
    host=db["HOST"],
    user=db["USER"],
    password=db["PASSWORD"],
    database=db["NAME"],
    port=db["PORT"]  # Make sure to use the correct port
    )
    cursor = con.cursor(dictionary=True)
    cursor.callproc('sp_employee_delete', (id,))
    con.commit()
    cursor.close()
    con.close()
    return redirect('/employee')

def managers():
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"] 
    )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT Manager_id, FullName FROM tbl_manager")
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    con.close()
    return results
