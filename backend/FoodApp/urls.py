
from django.urls import path
from .views import *

urlpatterns = [
    path('menu', getAllMenuItems),
    path('menu/<int:id>', getOneMenuItem),
    path('menu/add', addItem),
    
    
]
