from django.urls import path,re_path
from . import views
urlpatterns=[
path('bonjour/<str:classe>/',views.Hello,name="bonjour"),  
path('listmedecins/',views.ListMedecin,name="listmedecin"),
re_path(r'^detailsmedecin/(?P<doctor_id>[0-9]+)$',views.DetailMedecin,name="DetailMedecin"),
path('patients/', views.ListPatient, name='list_patient'),
path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
]