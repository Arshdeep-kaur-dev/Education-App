from django.shortcuts import redirect, render
from django.http import HttpResponse
from schoolapp.forms import studentregistrationform
from schoolapp.models import contact, studentregistration, latestnews

# Create your views here.

def homeview(request):
    return render(request, 'schoolapp/home.html')

def aboutview(request):
    return render(request, 'schoolapp/about.html')

def photoes(request):
    return render(request, 'schoolapp/photoes.html')

def videos(request):
    return render(request, 'schoolapp/videos.html')

def regisrationview(request):
    form = studentregistrationform()
    if request.method == 'POST':
        form = studentregistrationform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('registration')
    return render(request, 'schoolapp/registration.html', {'form': form})

def adminview(request):
     students = studentregistration.objects.all()
     contacts = contact.objects.all()
     return render(request, 'schoolapp/admin.html', {'students': students, 'contacts': contacts})

def latestnewsview(request):
    news = latestnews.objects.all()
    return render(request, 'schoolapp/latestnews.html', {'news': news})

def contactview(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        message = request.POST.get('message')

        contact.objects.create(name=name, phone=phone, email=email, message=message)
        return redirect('contact')

    return render(request, 'schoolapp/contact.html')

def baseview(request):
    return render(request, 'schoolapp/base.html')

def python(request):
    return render(request, 'schoolapp/python.html')

def analytics(request):
    return render(request, 'schoolapp/analytics.html')

def cybersecurity(request):
    return render(request, 'schoolapp/cybersecurity.html')