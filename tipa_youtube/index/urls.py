from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('category/<int:pk>/', views.category_page, name='category'),
    path('video_page/<int:pk>/', views.video_page, name='video_page'),
    path('my_video/', views.my_video, name='my_video'),
    path('add_video/', views.add_video, name='add_video'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.Register.as_view(), name='register'),
]