from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver

@receiver(post_migrate)
def create_roles(sender, **kwargs):
    # Create groups
    Admin, _ = Group.objects.get_or_create(name='Admin')
    Media, _ = Group.objects.get_or_create(name='Media')
    Member, _ = Group.objects.get_or_create(name='Member')

    perms = Permission.objects.filter(codename__in=[
        'add_post', 'change_post', 'view_post',
    ])
    
    Media.permissions.set(perms)