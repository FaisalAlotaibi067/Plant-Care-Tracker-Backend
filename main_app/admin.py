from django.contrib import admin
from .views import Plant, Maintenance, Material,Schedule
# Register your models here.
admin.site.register(Plant)
admin.site.register(Maintenance)
admin.site.register(Material)
admin.site.register(Schedule)