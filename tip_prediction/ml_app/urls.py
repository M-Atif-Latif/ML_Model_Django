from django.urls import path
from . import views

app_name = 'ml_app'

urlpatterns = [
    path('', views.landing, name='home'),
    path('predict/', views.predict, name='predict'),
]
