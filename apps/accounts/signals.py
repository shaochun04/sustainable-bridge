from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import MemberProfile, User


@receiver(post_save, sender=User)
def ensure_profile(sender, instance, created, **kwargs):
    if created:
        MemberProfile.objects.create(user=instance)

