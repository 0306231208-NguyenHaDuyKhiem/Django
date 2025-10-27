from django.http import HttpResponse
from django.shortcuts import render,get_object_or_404
from .models import Hotel
from .models import KhachHang
from .models import DatPhong
from django.contrib import messages
from django.shortcuts import render, redirect
def index(request):
    return render(request, 'polls/Home.html') 
def home(request):
    hotels=Hotel.objects.all()
    return render(request, 'polls/Home.html',{'hotels': hotels})
def SortByName(request):
    hotels=Hotel.objects.all().order_by('-HotelName')
    return render(request, 'polls/Home.html',{'hotels': hotels})
def SortByRating(request):
    hotels=Hotel.objects.all().order_by('-Rating')
    return render(request, 'polls/Home.html',{'hotels': hotels})
def SortByRoom(request):
    hotels=Hotel.objects.all().order_by('-RoomAvailable')
    return render(request, 'polls/Home.html',{'hotels': hotels})
def ChiTietKhachSan(request,id):
    hotels=Hotel.objects.get(id=id)
    return render(request, 'polls/ChiTietKhachSan.html',{"hotels":hotels})

def Search(request):
    query = request.GET.get('search')
    results = []
    if query:
        results = Hotel.objects.filter(Location__contains=query)
    return render(request,'polls/Home.html', {'hotels': results})

def addKH(request, id):
    if request.method == 'POST':
        hotel = Hotel.objects.get(pk=id) 
        Hoten = request.POST['fullName']
        gmail = request.POST['Email']
        Price = request.POST['tongTien']
        sl=int(request.POST['sl'])
        
        Price = Price.replace('.', '').replace(',', '').replace('VNĐ', '')  # Loại bỏ dấu ',' và ' VND'
        print(sl)
        try:
            Price = float(Price)
        except ValueError:
            Price = 0  
     
        a = KhachHang.objects.filter(Email=gmail).first()
        if a:
           
            dat=DatPhong(
                HotelName=hotel,
                UserName = a,
                BookingCost=Price
            )
            dat.save()
            messages.success(request,
    f"Đặt phòng thành công<br>"
    f"Tên người đặt: {Hoten}<br>"
    f"Email: {gmail}<br>"
    f"Khách sạn: {hotel.HotelName}<br>"
    f"Giá tiền: {Price}"
)           
            hotel.RoomAvailable -=sl
            hotel.save()
            
            return redirect('home')  
        else:
       
            new_KH = KhachHang(
                UserName=Hoten,
                Email=gmail,
      
            )
            new_KH.save()
            b= KhachHang.objects.filter(Email=gmail).first()
            dat=DatPhong(
                HotelName=hotel,
                UserName = b,
                BookingCost=Price
            )
            dat.save()
            hotel.RoomAvailable -= sl
            hotel.save()
            messages.success(request,
            f"Đặt phòng thành công<br>"
            f"Tên người đặt: {Hoten}<br>"
            f"Email: {gmail}<br>"
            f"Khách sạn: {hotel.HotelName}<br>"
            f"Giá tiền: {Price}"
             )
     
            return redirect('home')
        
def selectkhachhang(request):
    rows = KhachHang.objects.all()
    return render(request,'polls/khachHang.html', {'khachhang': rows})


def booking_data(request):
    bookings = DatPhong.objects.all()  # Hoặc các truy vấn khác bạn cần
    return render(request, 'admin/booking_data.html', {'bookings': bookings})