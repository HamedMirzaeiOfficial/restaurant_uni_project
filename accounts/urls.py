from django.urls import path
from .views import *

urlpatterns = [
    path('user_register/', user_register, name='user_register'), 
    path('vendor_register/', vendor_register, name='vendor_register'), 
    path('login/', login, name='login'), 
    path('logout/', logout, name='logout'), 
    path('dashboard/', dashboard, name='dashboard'), 
    

]