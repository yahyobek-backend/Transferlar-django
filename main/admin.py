from django.contrib import admin

from main.models import *


 # Register your models here.

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name','president', 'coach', 'found_date', 'country')
    list_filter = ('country',)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'number', 'position', 'price', 'birth_date', 'club', 'country')
    list_filter = ('club','country')

@admin.register(Transfer)
class TransferAdmin(admin.ModelAdmin):
    list_display = ('player', 'old_club', 'new_club', 'price', 'price_tft', 'season')

