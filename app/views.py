from django.shortcuts import render, redirect
from django.contrib import messages

# Create your views here.
def Home(request):
    return render(request , "home.html")

def navbar(request):
    return render(request , "navbar.html" )

def about(request):
    return render(request , "about.html" )

def skill(request):
    return render(request , "skill.html" )

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Here you can add email sending logic or save to database
        # For now, showing success message
        messages.success(request, f"Thank you {name}! Your message has been received. I'll get back to you soon!")
        return redirect('contact')

    return render(request , "contact.html" )

# Custom 404 Error Handler
def custom_404(request, exception):
    return render(request, '404.html', status=404)