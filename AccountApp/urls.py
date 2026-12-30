from django.urls import path,re_path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
path('bonjour/<str:classe>/',views.Hello,name="bonjour"),  
path('listmedecins/',views.ListMedecin,name="listmedecin"),
re_path(r'^detailsmedecin/(?P<doctor_id>[0-9]+)$',views.DetailMedecin,
        name="DetailMedecin"),
path('patients/', views.ListPatient, name='list_patient'),
path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
path('',views.home,name='home'),
path('login/',auth_views.LoginView.as_view(),name='login'),
path('logout',auth_views.LogoutView.as_view(),name='logout'),



]