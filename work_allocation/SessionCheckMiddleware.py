from django.shortcuts import redirect

class SessionCheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self,request):
        path = request.path
        role = request.session.get('Role')

        if path.startswith("/login"):
            pass
        elif role == "Admin":
            pass
        elif role == "Manager":
            if path.startswith("/manager"):
                return redirect('/login')
        elif role == "Employee":
             if not path.startswith("/task"):
                return redirect('/login')
             if path.startswith("/task/add") or path.startswith("/task/delete"):
                return redirect('/login')
        else:
            return redirect('/login')
        
        return self.get_response(request)
       
