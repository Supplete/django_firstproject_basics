from django.urls import path
from deepseek import views

urlpatterns=[
path('',views.home,name='my_home'),
path('services/',views.services,name='my_services'),
path('gallery/',views.gallery,name='my_gallery')
]