from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.auth_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.lobby_view, name='lobby'),
    path('arena/<str:room_name>/', views.arena_view, name='arena'),
]
