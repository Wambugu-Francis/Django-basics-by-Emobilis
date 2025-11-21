from django.urls import path
from Mojasafi import views

urlpatterns=[
    path('',views.home,name='home_page'),
    path('about/',views.about,name='about_us_page'),
    path('contact/',views.contact,name='contact_us_page'),
    path('ourproducts/',views.ourproducts,name='ourproducts_page'),
    path('ourservices/',views.ourservices,name='ourservices_page'),
    path('gallery/',views.gallery,name='gallery_page'),



]
