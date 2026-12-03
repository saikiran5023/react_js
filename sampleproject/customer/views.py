from django.shortcuts import render, HttpResponse
from .models import customers

# Create your views here.
def  home(request):
    return render(request, "home.html")
def about(request):
    return render(request,"about.html")
def registration(request):
    if request.method == "POST":
        n = request.POST["name"]
        e = request.POST["email"]
        c = request.POST["contact"]

        obj = customers(name=n, email=e, contact=c)
        obj.save()


        return HttpResponse ( "Registration sucessfully completed")
    else:
        return HttpResponse("fail")

