from django.urls import path

from blog import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostListView.as_view(), name='blog-list'),
    path('<int:pk>/', views.blog_detail, name='blog-detail'),
    path('<int:pk>/comment/', views.comment_like, name='comment-like'),
]
