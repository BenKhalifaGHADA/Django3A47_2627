from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

#Validateurs réutilisables
phone_validator=RegexValidator(
    regex=r'^\d{8}$',
    message="Le numero de telephone doit contenir exactement 8 chiffres"
)

national_id_validator=RegexValidator(
    regex=r'^\d{8}$',
    message="Le CIN invalide",
)

def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(" La date doit ^tre antérieure à la date de jour")


################################################""""""
class User(AbstractUser):
    pass
class Speciality(models.Model):
    name=models.CharField()
    class Meta:
        verbose_name= "Specialité"
        verbose_name_plural= "Spécilaités"
        ordering= ['name']
    
  
    def __str__(self):
        return self.name
        
class Doctor(User):
    licence_number=models.CharField(max_length=6, unique=True 
     
                                    , validators=[MinLengthValidator(6)])
    specialities=models.ManyToManyField(Speciality,
                                        related_name='doctors', 
                                        blank=True)
    class Meta:
            verbose_name="Médecin"
            verbose_name_plural="Médecins"
            ordering= ['licence_number'] 
        
    def __str__(self):
               return f"Dr {self.first_name} {self.last_name}" 
# Create your models here.

class Patient(User):
    #national_id=models.CharField(max_length=8, unique=True ,validators=
                              #   [RegexValidator(r'^\d{8}$')])
    national_id=models.CharField(max_length=8, unique=True ,validators=
                                 [national_id_validator])

    phone=models.CharField(max_length=8, unique=True ,validators=
                                     [phone_validator])
    #methode1
    #birth_date=models.DateField(validators=[validate_past_date])
    
    #method2
    birth_date=models.DateField()
    def clean(self):
        super().clean()
        if self.birth_date >= timezone.localdate():
            raise ValidationError("La date de naissance doit être antérieure à la date d'aujourd'hui.")
 
    class Meta:        
        verbose_name="Patient"
        verbose_name_plural="Patients"
        ordering= ['national_id'] 


        
    def __str__(self):
            return f"Mr/Mme {self.first_name} {self.last_name}" 
