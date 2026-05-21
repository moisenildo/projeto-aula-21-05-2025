from django.urls import path

from .views import (
    ProfessorCreateView,
    ProfessorDeleteView,
    ProfessorListView,
    ProfessorUpdateView,
)


urlpatterns = [
    path('professors/', ProfessorListView.as_view(), name='professor-list'),
    path('professors/create/', ProfessorCreateView.as_view(), name='professor-create'),
    path('professors/<int:pk>/update/', ProfessorUpdateView.as_view(), name='professor-update'),
    path('professors/<int:pk>/delete/', ProfessorDeleteView.as_view(), name='professor-delete'),
]
