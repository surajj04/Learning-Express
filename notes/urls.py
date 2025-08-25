from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('notes/', views.notes, name='notes'),
    path('notes/<int:id>/', views.view_note, name='view_note'),
    path('notes/create/', views.create_note, name='create_note')
]
