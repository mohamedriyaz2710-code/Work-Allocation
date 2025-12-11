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
    cursor.execute('''
    SELECT
(SELECT COUNT(*) FROM tbl_manager) AS 'manager_count',
(SELECT COUNT(*) FROM tbl_employee) AS 'employee_count',
(SELECT COUNT(*) FROM tbl_task) AS 'task_count';
''')
    result = cursor.fetchone()
    con.commit()
    cursor.close()
    con.close()
    return render(request, 'Dashboard/index.html', {'dashboard': result})