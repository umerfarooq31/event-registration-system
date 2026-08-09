from django.contrib import admin
from . models import Event, Registration
# Register your models here.

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id','title','location','start_date','end_date','capacity')
    list_filter = ('start_date','end_date','location')
    search_fields = ('title','location')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('id','user','event','registered_at')
    list_filter = ('registered_at',)
    search_fields = ('user__username','event__title')