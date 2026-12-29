from django.shortcuts import render
from django.http import  HttpResponse,Http404
from .models import Doctor,Patient
from django.views.generic import ListView
def Hello(request,classe):
    return HttpResponse(f"Hello {classe}")

# Create your views here.
def ListMedecin(request):
    doctors=Doctor.objects.all()
    return render(request,
                  'AccountApp/listMedecin.html',
                  {'doctors':doctors})

def DetailMedecin(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas.")
    context = {
        'doctor': doctor,
        'appointments': doctor.appointment.all(),
    }
    return render(request, 'AccountApp/detail_medecin.html', context)

def ListPatient(request):
    patients = Patient.objects.all()
    return render(request, 'AccountApp/list_patient.html', {'patients': patients})

class ListMedecinView(ListView):
    model = Doctor
    template_name = 'AccountApp/listMedecin.html'
    context_object_name = 'doctors'
