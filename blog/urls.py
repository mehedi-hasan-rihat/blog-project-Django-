from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),           # Homepage: list all posts
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),  # Single post
    path('create/', views.create_post, name='create_post'),

]
