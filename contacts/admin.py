from django.contrib import admin
from .models import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):

        if self.model.objects.counts() >= 1:
            return False
        return super().has_add_permission(request)

admin.site.register(Contact, ContactAdmin)
