from django.shortcuts import render, redirect
from .models import Contact

def contact(request):
    return render(request, "contact.html")
    #return redirect("contact")   # Prevent duplicate submission
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Basic validation
        if name and email and subject and message:
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )


    #from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def about(request):
    return render(request,"about.html")