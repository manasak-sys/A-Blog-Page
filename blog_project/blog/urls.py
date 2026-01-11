# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Homepage route (Step 8)
    path('', views.home, name='blog-home'),
    
    # Single Post route (Bonus Step)
    path('posts/<int:id>/', views.post_detail, name='post-detail'),
]