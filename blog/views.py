from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required
from .models import Post

@login_required
def member_dashboard(request):
    posts = Post.objects.all()
    return render(request, 'dashboard/member.html', {'posts': posts})

@login_required
@permission_required('blog.add_post')

def media_dashboard(request):
   post = Post.objects.all()
   return render(request, 'dashboard/media.html', {'posts': post})

@login_required
def admin_dashboard(request):
    users = request.user.__class__.objects.all()
    return render(request, 'dashboard/admin.html', {'users': users})