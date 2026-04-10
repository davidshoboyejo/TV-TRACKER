from django.urls import path
from . import views

urlpatterns = [
    path('', views.ShowList.as_view(), name='show_list'),
    path('<int:pk>/', views.ShowDetail.as_view(), name='show_detail'),
]