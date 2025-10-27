from django.contrib import admin
from .models import KhachHang, Hotel, DatPhong
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.urls import path  # Đảm bảo bạn đã import path từ django.urls
from django.template.response import TemplateResponse
admin.site.register(KhachHang)
admin.site.register(Hotel)



@admin.register(DatPhong)
class DatPhongAdmin(admin.ModelAdmin):
    list_display = ('UserName', 'HotelName', 'BookingCost')

    change_form_template="admin/show_booking_info.html"
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                'show-booking-info/',
                self.admin_site.admin_view(self.show_booking_info),
                name='show_booking_info',
            ),
        ]
        return custom_urls + urls
   
    def show_booking_info(self, request):
        data = DatPhong.objects.select_related('UserName', 'HotelName').all()
        context = dict(
            self.admin_site.each_context(request),
            bookings=data,
        )
        return TemplateResponse(request, "admin/show_booking_info.html", context)
      