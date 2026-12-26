from django.urls import path
from . import views

urlpatterns = [
    path('', views.counter_search, name='counter_search'),
]