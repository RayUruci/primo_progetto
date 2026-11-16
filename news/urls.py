from django.urls import path
from .views import home, articoloDetailView, listaArticoli

app_name = "news"  

urlpatterns = [
    path("", home, name="homeview"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"), 
    path("lista_articoli/<int:pk>", articoloDetailView, name="lista_articoli"), 
    path("lista_articoli", articoloDetailView, name="lista_articoli"),  
 
]