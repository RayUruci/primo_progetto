from django.urls import path
from .views import home, articoloDetailView, listaArticoli, queryBase, giornalista_detail, index_news, listaGiornalisti

app_name = "news"  

urlpatterns = [
    path("", home, name="homeview"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"), 
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("query_base", queryBase, name="query_base"),
    path("lista_Giornalisti", listaGiornalisti, name="listaGiornalisti"),
    path("giornalista_detail/<int:pk>", giornalista_detail, name="giornalista_detail"),
    path("index_news", index_news, name="index_news" ),

]