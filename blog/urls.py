from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('post/<slug:slug>/', views.post_detail_view, name='post_detail'),

    path('post/<slug:slug>/comment/', views.add_comment, name='add_comment'),
    path('post/<slug:slug>/like/', views.toggle_like, name='toggle_like'),
]