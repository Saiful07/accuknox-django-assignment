import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def test_signal(sender, instance, created, **kwargs):
    if not created:
        return

    print("---- SIGNAL START ----", flush=True)
    print("Signal thread ID:", threading.get_ident(), flush=True)

    time.sleep(5)

    print("---- SIGNAL END ----", flush=True)
