from django.shortcuts import  render, HttpResponse

# Create your views here.

def login_view(request):
    print("login view called")
    return HttpResponse("<marquee><h1 style='color: red;'>My first login page</h1></marquee>")