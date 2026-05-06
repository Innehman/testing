from django.contrib import admin
from django.urls import path, include
from blog.admin import custom_admin_site


urlpatterns = [
    path('', include('accounts.urls'), name='accounts'),
    path('admin/', custom_admin_site.urls),
    path('dashboard/', include('blog.urls')),
    path('add/', admin.site.urls),
]
