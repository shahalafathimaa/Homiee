"""
URL configuration for Homeservice project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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


from Homiee.views import *



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',  homefn),
    path('services/',servicesfn),
    path('signup/',signupfn),
    path('about/',aboutfn),
    path('login/',loginfn),
    path('contact/',contactfn),

    path('customer/', customer_dashboard),
    path('provider/', provider_dashboard),
    path('admin-dashboard/', admin_dashboard),


     path('plumbing/',plumbingfn),
     path('carpentry/',carpentryfn),
     path('cleaning/',cleaningfn),
     path('painting/',paintingfn),
     path('electrical/',electricalfn),
     path('garden/',gardeningfn),
     
     path('addnewservice/<int:p_id>',create_service),
     path('listservice/',service_list),
     path('servicedetail/<int:p_id>',service_detail),
     path('updateservice/<int:p_id>',update_service),
     path('deleteservice/<int:p_id>',delete_service),


    

    
]


   



