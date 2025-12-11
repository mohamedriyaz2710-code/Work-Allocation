from django.shortcuts import render, redirect
from django.conf import settings
import mysql.connector as sql

def index(request):
    if request.method == "POST":
        Email = request.POST.get("Email")
        Password = request.POST.get("Password")

        if Email == "admin@gmail.com" and Password=="123":
            request.session['Role'] = 'Admin'
            request.session['User_Name'] = 'Admin'
            return redirect('/')
        db = settings.DATABASES['mysql']
        con = sql.connect(
            host=db["HOST"],
            user=db["USER"],
            password=db["PASSWORD"],
            database=db["NAME"],
            port=db["PORT"]
        )
        cursor = con.cursor(dictionary=True)
        query="""
        SELECT Manager_id AS User_id, FullName, 'Manager' AS Role FROM tbl_manager WHERE Email=%s AND Password=%s
        UNION
        SELECT Employee_id AS User_id, FullName, 'Employee' AS Role FROM tbl_employee WHERE Email=%s AND Password=%s;
        """
        params = (Email, Password, Email, Password)
        cursor.execute(query,params)
        result = cursor.fetchone()
        con.commit()
        cursor.close()
        print(result)
        if result is None:
            return render(request, 'Login/index.html', {'error': 'Invalid Email or Password'})
        else:
            request.session['Role'] = result['Role']
            request.session['User_id'] = result['User_id']
            request.session['User_Name'] = result['FullName']
            
            if result['Role'] == 'Manager':
                 print("Role: Manager")
                 return redirect('/employee')
            else:
                 print("Role: Employee")
                 return redirect('/task')
    return render(request, 'Login/index.html')

def logout(request):
    if 'Role' in request.session:
        del request.session['Role']
    if 'User_id' in request.session:
        del request.session['User_id']  
    return redirect('/login')