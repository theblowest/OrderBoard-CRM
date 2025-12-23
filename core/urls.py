from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create-order/', views.create_order, name='create_order'),
    path('export/csv/', views.download_csv, name='download_csv'),
    path('export/invoice/<int:order_id>/', views.download_invoice, name='download_invoice'),
]