from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("home/", views.home, name="home"),
    path("home/SortByName/", views.SortByName, name="SortByName"),
    path("home/SortByRating/", views.SortByRating, name="SortByRating"),
    path("home/SortByRoom/", views.SortByRoom, name="SortByRoom"),
    path('home/search/', views.Search, name='Search'),
    path("home/chiTietKhachSan/<int:id>/",views.ChiTietKhachSan,name="ChiTietKhachSan"),
    path('home/chiTietKhachSan/<int:id>/addKH/', views.addKH, name='addKH'),
    path('home/khachhang/', views.selectkhachhang,name='khachhang'),
   
    path('admin/hotel/booking/booking_data/', views.booking_data, name='booking_data'),
     path('admin/hotel/booking/booking_data/', views.booking_data, name='booking_data'),
  
]