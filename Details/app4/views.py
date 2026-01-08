
from django.shortcuts import render,redirect
from .models import Student
from .forms import Registration

# Create your views here.
def register(request):
    form = Registration(request.POST)
    if request.method == "POST":
        if form.is_valid():
            name = form.cleaned_data["name"]
            age = form.cleaned_data["age"]
            phno = form.cleaned_data["phno"]
            d1 = Student(name=name,age=age,phno=phno)
            d1.save()
            return redirect('register')
        else:
            form = Registration()
    return render(request,'register.html',{'form': form})
