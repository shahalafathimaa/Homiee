from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login
from .models import Profile
from django.contrib import messages
from .models import Service
from .forms import ServiceForm

from django.contrib.auth.decorators import login_required



from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login



@login_required
def dashboard(request):
    return render(request, 'dashboard.html')



def homefn(request):
    return render(request,"home.html")


def servicesfn(request):
    return render(request,"services.html")


def contactfn(request):
    return render(request,"contact.html")


def signupfn(request):
    
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")

        print(name, email, password, role)

    return render(request, "signup.html")


def aboutfn(request):
    return render(request,"about.html")




def loginfn(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")

        if not email or not password:
            messages.error(request, "Please fill all fields")
            return redirect('/login/')

        # simple role-based redirect
        if role == "customer":
            return redirect('/customer/')
        elif role == "provider":
            return redirect('/provider/')
        elif role == "admin":
            return redirect('/dashboard/')

    return render(request, "login.html")


    









def customer_dashboard(request):
    return render(request, "customer.html")

def provider_dashboard(request):
    return render(request, "provider.html")

def admin_dashboard(request):
    return render(request, "dashboard.html")




def plumbingfn(request):
    return render(request,"plumbing.html")

def carpentryfn(request):
    return render(request,"carpentry.html")

def cleaningfn(request):
    return render(request,"cleaning.html")

def paintingfn(request):
    return render(request,"painting.html")

def electricalfn(request):
    return render(request,"electrical.html")

def gardeningfn(request):
    return render(request,"gardeninglandscaping.html")







# CREATE - Add new service
def create_service(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'services/create.html', {'form': form})


# READ - List all services
def service_list(request):
    services = Service.objects.all().order_by('-created_at')
    return render(request, 'services/list.html', {'services': services})


# READ - Single service detail
def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk)
    return render(request, 'services/detail.html', {'service': service})


# UPDATE
def update_service(request, pk):
    service = get_object_or_404(Service, pk=pk)
    form = ServiceForm(request.POST or None, instance=service)
    
    if form.is_valid():
        form.save()
        return redirect('service_list')

    return render(request, 'services/update.html', {'form': form})


# DELETE
def delete_service(request, pk):
    service = get_object_or_404(Service, pk=pk)

    if request.method == "POST":
        service.delete()
        return redirect('service_list')

    return render(request, 'services/delete.html', {'service': service})