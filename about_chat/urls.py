from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('register/', views.register_view, name="register"),
    path('create/', views.create_post, name="create_post"),
    path('post/<int:id>/', views.post_detail, name="post_detail"),
    path('like/<int:id>/', views.like_post, name='like_post'),
    path('logout/', views.logout_view, name="logout"),
    path('login/', views.login_view, name='login'),
]
