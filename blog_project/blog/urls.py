from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('post/<int:pk>/<str:action>/', views.like_dislike_post, name='like_dislike_post'),
    # Create new post
    path('post/new/', views.post_create, name='post_create'),
    path('profile/', views.profile_view, name='profile'),
]
