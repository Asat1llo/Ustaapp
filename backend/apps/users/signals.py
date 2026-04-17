from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, WorkerProfile, ClientProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create profile based on user role"""
    if created:
        if instance.role == 'worker':
            WorkerProfile.objects.create(user=instance)
        elif instance.role == 'client':
            ClientProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save profile when user is saved"""
    if instance.role == 'worker' and hasattr(instance, 'worker_profile'):
        instance.worker_profile.save()
    elif instance.role == 'client' and hasattr(instance, 'client_profile'):
        instance.client_profile.save()
