from django.shortcuts import render,redirect
from django.http import  HttpResponse,Http404
from .models import Doctor,Patient
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required

def Hello(request,classe):
    return HttpResponse(f"Hello {classe}")

# Create your views here.
def ListMedecin(request):
    dr=Doctor.objects.all()
    return render(request,
                  'AccountApp/listMedecin.html',
                  {'doctors':dr})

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

@login_required
def home(request):
    #return redirect('list_medecin')
    user=request.user
    if hasattr(user,'patient'):
        return redirect ('mes_rdv', patient_id=user.pk)
    if hasattr(user,'doctor'):
            return redirect ('DetailMedecin', doctor_id=user.pk)
    if user.is_staff:
        return redirect('list_patient')
    return redirect ('list_medecin')

