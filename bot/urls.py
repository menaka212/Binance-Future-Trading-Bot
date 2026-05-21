from django.urls import path
from .views import create_order,home, logs_view

urlpatterns = [
    
    path('', home, name='home'),
    path('logs/', logs_view, name='logs'),
    path('api/order/', create_order),
]