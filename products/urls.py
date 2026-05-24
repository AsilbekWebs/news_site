from django.urls import path
from .views import *

urlpatterns = [
    path('list/', news_list, name='list'),
    path('created/', news_created, name='created'),
    path('detail/<int:pk>/', news_detail, name='detail'),
    path('update/<int:pk>/', news_update, name='update'),
    path('delete/<int:pk>/', news_delete, name='delete'),
]