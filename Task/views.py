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
    if request.session.get('Role')!= 'Employee':
        cursor.execute("SELECT * FROM tbl_task")
    else:
        cursor.execute("SELECT * FROM tbl_task where Employee_id=%s", (request.session.get('User_id'),))
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    return render(request, 'Task/index.html', {'tasks': results})

def emp_index(request, id):
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"] 
    )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_task where Employee_id=%s", (id ,))
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    return render(request, 'Task/index.html', {'tasks': results})

def add(request):
    if request.method == 'POST':
        TaskName = request.POST.get('TaskName')
        Description = request.POST.get('Description')
        Priority = request.POST.get('Priority')
        AssignedDate = request.POST.get('AssignedDate')
        Deadline = request.POST.get('Deadline')
        Status = request.POST.get('Status')
        Employee_id = request.POST.get('Employee_id')
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]  # Make sure to use the correct port
        )
        cursor = con.cursor(dictionary=True)
        params = (TaskName, Description, Priority, AssignedDate, Deadline, Status, Employee_id)
        cursor.callproc('sp_task_insert', params)
        con.commit()
        cursor.close()
        
        return redirect('/task')
    return render(request, 'Task/add.html',{"employees":employees()})

def edit(request, id):

    if request.method == 'POST':
        if request.session.get('Role')!= 'Employee':
            TaskName = request.POST.get('TaskName')
            Description = request.POST.get('Description')
            Priority = request.POST.get('Priority')
            AssignedDate = request.POST.get('AssignedDate')
            Deadline = request.POST.get('Deadline')
            Status = request.POST.get('Status')
            Employee_id = request.POST.get('Employee_id')

            db = settings.DATABASES['mysql']
            con = sql.connect(
                host=db["HOST"],
                user=db["USER"],
                password=db["PASSWORD"],
                database=db["NAME"],
                port=db["PORT"]  # Make sure to use the correct port
            )
            cursor = con.cursor(dictionary=True)
            params = (id, TaskName, Description, Priority, AssignedDate, Deadline, Status, Employee_id)
            cursor.callproc('sp_task_update', params)
            con.commit()
            cursor.close()
        else:
            Status = request.POST.get('Status')
            db = settings.DATABASES['mysql']
            con = sql.connect(
                host=db["HOST"],
                user=db["USER"],
                password=db["PASSWORD"],
                database=db["NAME"],
                port=db["PORT"]  # Make sure to use the correct port
            )
            cursor = con.cursor(dictionary=True)
            params = (id, Status)
            cursor.callproc('sp_task_update_employee', params)
            con.commit()
            cursor.close()
        return redirect('/task')
    
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"]  # Make sure to use the correct port
     )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_task where Task_id= %s", (id,))
    result = cursor.fetchone()
    result['AssignedDate'] = result['AssignedDate'].strftime('%Y-%m-%d')
    result['Deadline'] = result['Deadline'].strftime('%Y-%m-%d')
    con.commit()
    cursor.close()
    return render(request, 'Task/edit.html' ,{'task': result, "employees":employees()})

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
    cursor.callproc('sp_task_delete', (id,))
    con.commit()
    cursor.close()
    return redirect('/task')

def employees():
    db = settings.DATABASES['mysql']
    con = sql.connect(
        host=db["HOST"],
        user=db["USER"],
        password=db["PASSWORD"],
        database=db["NAME"],
        port=db["PORT"] 
    )
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT Employee_id, FullName FROM tbl_employee")
    results = cursor.fetchall()
    con.commit()
    cursor.close()
    return results
