from django.urls import path
 
from . import views
 
urlpatterns = [
    path('<int:patient_id>/', views.MesRdv, name='mes_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
    path('detail/<int:pk>/', views.DetailRdvView.as_view(), name='detail_rdv_generique'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
    path('modifier/<int:pk>/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.AnnulerRdv, name='annuler_rdv'),
    path('supprimer/<int:pk>/', views.DeleteRdv.as_view(), name='delete_rdv'),
]
