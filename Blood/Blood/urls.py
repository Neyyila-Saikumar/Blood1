"""
URL configuration for Blood project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app9 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',views.home,name='home'),
    path('donor_reg',views.donor_reg,name='donor_reg'),
    path('donors_list',views.donors_list,name='donors_list'),
    path('donor_req/',views.donor_req,name='donor_req'),
    path('request_list/',views.request_list,name='request_list'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('update/<int:id>/',views.update,name='update'),
    path('search/',views.search,name='search'),


]
