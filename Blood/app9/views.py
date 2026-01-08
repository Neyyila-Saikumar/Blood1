from django.shortcuts import render, redirect
from .forms import Donor_form, Request_form
from .models import Blood_donors,Blood_request
from .import forms


# Create your views here.

def home(request):
    return render(request,'home.html')

def donor_reg(request):
    if request.method == "POST":
        form = Donor_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')   # 👈 redirect after POST
    else:
        form = Donor_form()

    return render(request, 'donors_register.html', {'form': form})


def donors_list(request):
    donors = Blood_donors.objects.all()
    return render(request,'donors.html',{'f': donors})

def delete(request, id):
    if request.method == "POST":
        Blood_donors.objects.filter(donor_id=id).delete()
    return redirect('donors_list')

def update(request, id):
    donor = Blood_donors.objects.get(donor_id=id)   # get single record
    if request.method == "POST":
        form = Donor_form(request.POST, instance=donor)
        if form.is_valid():
            form.save()
            return redirect('donors_list')
    else:
        form = Donor_form(instance=donor)
    return render(request, 'update.html', {'form': form})

def search(request):
    bg = request.POST.get('blood_group')
    donors = Blood_donors.objects.filter(blood_group=bg)
    return render(request,'search.html',{'d': donors})

def donor_req(request):
    if request.method == "POST":
        form = Request_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = Request_form()
    return render(request,'donor_request.html',{'form': form})

def request_list(request):
    requests = Blood_request.objects.all()
    return render(request,'request_list.html',{'r': requests})


