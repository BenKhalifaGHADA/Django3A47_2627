from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Patient, Doctor, Speciality


# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    #Formulaire de création :
    #username,mot de passe haché
    #+identité
    add_fieldsets = UserAdmin.add_fieldsets+(
        ("Informations personnelles",{
            "classes":("wide",),
            "fields":("first_name","last_name","email",),
        }),
    )

@admin.register(Speciality)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',) 
    ordering = ('name',)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email',) 
    search_fields = ('email',)
    ordering = ('username',)
    list_per_page = 5
    list_filter = ('username','email',)
    fieldsets = (
        ("Compte",{"fields":("username","first_name","last_name","email")}),
        ("Patient",{"fields":("national_id","phone","birth_date")}),
    )
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'licence_number',)
    search_fields = ('licence_number',)
    ordering = ('licence_number',)
    list_filter = ('specialities','username',)
    filter_horizontal = ('specialities',)
    list_per_page = 5
    fieldsets = (
        ("Compte",{"fields":("username","first_name","last_name","email")}),
        ("Médecin",{"fields":("licence_number","specialities")}),
    )

    