from django.urls import path

from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostList.as_view(), name='index'),
    path('about/', views.About.as_view(), name='about'),
    path('post/<int:pk>', views.PostDetail.as_view(), name='post_detail'),
]
