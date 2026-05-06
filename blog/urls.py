from django.urls import path
from .views import member_dashboard, media_dashboard, admin_dashboard

urlpatterns = [
    path('member/', member_dashboard, name='member_dashboard'),
    path('media/', media_dashboard, name='media_dashboard'),
    path('admin/', admin_dashboard, name='admin_dashboard'),
    
]
