from django.db import models

class KhachHang(models.Model):
    UserName = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    def __str__(self):
        return self.UserName  # Thay self.name bằng self.tenKhachHang

class Hotel(models.Model):
    HotelName = models.CharField(max_length=100)
    RoomAvailable = models.IntegerField()
    Location = models.CharField(max_length=100)  # Cần max_length cho CharField
    Rating = models.IntegerField()
    PricePer = models.FloatField(default=0)
    img = models.ImageField(upload_to='hotels/', null=True, blank=True)  # Thêm trường hình ảnh


    def __str__(self):
        return self.HotelName  # Thay self.name bằng self.ten

class DatPhong(models.Model):
    UserName = models.ForeignKey(KhachHang, on_delete=models.CASCADE)  # Thay IntegerField bằng ForeignKey
    HotelName = models.ForeignKey(Hotel, on_delete=models.CASCADE)  # Thay IntegerField bằng ForeignKey
    BookingCost = models.IntegerField()

    def __str__(self):
       return f"DatPhong({self.UserName.UserName}, {self.HotelName.HotelName}, {self.BookingCost} VND)" # Tùy chọn, mô tả thông tin khi in đối tượng
    