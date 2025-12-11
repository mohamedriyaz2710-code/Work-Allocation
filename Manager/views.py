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
    cursor.execute("SELECT * FROM tbl_manager")
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    con.close()
    return render(request, 'Manager/index.html', {'managers': results})

def add(request):
    if request.method == 'POST':
        FullName = request.POST.get('FullName')
        Department = request.POST.get('Department')
        Email = request.POST.get('Email')
        Password = request.POST.get('Password')
        Phone = request.POST.get('Phone')
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]  # Make sure to use the correct port
        )
        cursor = con.cursor(dictionary=True)
        params = (FullName, Department, Email, Password, Phone)
        cursor.callproc('sp_manager_insert', params)
        con.commit()
        cursor.close()
        con.close()
        return redirect('/manager')
    return render(request, 'Manager/add.html')

def edit(request, id):

    if request.method == 'POST':
        FullName = request.POST.get('FullName')
        Department = request.POST.get('Department')
        Email = request.POST.get('Email')
        Password = request.POST.get('Password')
        Phone = request.POST.get('Phone')
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]  # Make sure to use the correct port
        )
        cursor = con.cursor(dictionary=True)
        params = (id, FullName, Department, Email, Password, Phone)
        cursor.callproc('sp_manager_update', params)
        con.commit()
        cursor.close()
        con.close()
        return redirect('/manager')
    
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"]  # Make sure to use the correct port
     )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_manager where Manager_id= %s", (id,))
    result = cursor.fetchone()
    con.commit()
    cursor.close()
    con.close()
    return render(request, 'Manager/edit.html' ,{'manager': result})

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
    cursor.callproc('sp_manager_delete', (id,))
    con.commit()
    cursor.close()
    con.close()
    return redirect('/manager')