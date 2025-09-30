from django.shortcuts import render,HttpResponse
from home.models import Contact
from datetime import datetime
from django.contrib import messages

# Create your views here.

def index(request):
    context={
        'name':"MOHIT JAIN",
        'car':"DEFENDER 110"
    }
    # return HttpResponse("Hello, This is Home Page of my first Django Project")
    return render(request,'index.html',context)

def about(request):
    # return HttpResponse("Hello, This is About Page of my first Django Project")
     return render(request,'about.html')
def services(request):
    # return HttpResponse("Hello, This is Services Page of my first Django Project")
     return render(request,'service.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        if name and email and phone and message:
            contact1 = Contact(
                name=name,
                email=email,
                phone=phone,
                desc=message,
                date=datetime.today()
            )
            contact1.save()
            messages.success(request, 'Your message has been sent!')

    return render(request, "contact.html")