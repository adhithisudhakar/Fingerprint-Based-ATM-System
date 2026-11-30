"""
URL configuration for my_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from atm import views
from django.conf.urls.static import static
from django.conf import settings

#urlpatterns = [
    #path('', views.atm),
    #path('admin/', views.atm),
    #path('home/', views.home),
    #path('product/', views.product),
    
#]
urlpatterns = [
  path('signup/', views.signup, name='signup'),
  path('signup/addrecord2/', views.addrecord2, name='addrecord2'),
  path('signup/addrecord2/addrecord/', views.addrecord, name='addrecord'),
  path('login/',views.login, name='login'),
  path('login/addrecord/', views.addrecord, name='addrecord'),
  path('privacy/', views.privacy, name='privacy'),
  path('contact/', views.contact, name='contact'),
  path('about/', views.about, name='about'),
  path('accounts/', views.accounts, name='accounts'),
  path('accounts/accountrecord/', views.accountrecord, name='accountrecord'),
  path('payments/', views.payments, name='payments'),
  path('payments/paymentrecord/', views.paymentrecord, name='paymentrecord'),
  path('accounts/accountrecord/paymentrecord/', views.paymentrecord, name='paymentrecord'),
  path('template/', views.template, name='template'),
  path('template/templaterecord/', views.templaterecord, name='templaterecord'),
  path('viewtransaction/', views.viewtransaction, name='viewtransaction'),
  path('profile/', views.profile, name='profile'),
  path('front/', views.front, name='front'),
  path('index/', views.index, name='index'),



  
]+static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)

