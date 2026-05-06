from django.contrib import admin
from django.db.models import Count
from django.contrib.auth.models import User
from django.utils.timezone import now
from datetime import timedelta
from .models import Post,Comment


admin.site.register(Post)
admin.site.register(Comment)

class CustomAdminSite(admin.AdminSite):
    site_header = "Church Admin"
    site_title = "Church Admin Portal"
    index_title = "Welcome to Church Admin PortalOO"
    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['total_posts'] = Post.objects.count()
        extra_context['total_comments'] = Comment.objects.count()
        # extra_context['active_users'] = User.objects.filter(last_login__gte=now()-timedelta(days=7)).count()
        extra_context['active_users'] = User.objects.count()
       
    # post in last 7 days
        last_7_days = now() - timedelta(days=7)
        post_last_week = (Post.objects.filter(created_at__gte=last_7_days)).extra(select={'date': 'DATE(created_at)'}).values('date').annotate(count=Count('id')).order_by('date')
        extra_context['chart_labels'] = [post['date'] for post in post_last_week]
        extra_context['chart_data'] = [post['count'] for post in post_last_week]
        return super().index(request, extra_context)

custom_admin_site = CustomAdminSite()
custom_admin_site.register(Post)
custom_admin_site.register(Comment)

# admin.site.site_header = "Church Admin"
# admin.site.site_title = "Church Admin Portal"
# admin.site.index_title = "Welcome to Church Admin Portal"

# Register your models here.
