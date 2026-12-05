from django.contrib import admin
from .models import Tour,  Service, TourDay

class TourDayInline(admin.TabularInline):
    model = TourDay
    extra = 1

class ServiceInline(admin.TabularInline):
        model = Service
        extra = 1

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    inlines = [TourDayInline, ServiceInline]

admin.site.register(Service)
admin.site.register(TourDay)