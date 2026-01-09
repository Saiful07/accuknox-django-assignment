import threading
from django.db import transaction
from django.http import HttpResponse
from .models import TestModel

def trigger_signal(request):
    print("---- VIEW START ----", flush=True)
    print("View thread ID:", threading.get_ident(), flush=True)

    try:
        with transaction.atomic():
            TestModel.objects.create(name="Created in view")
            raise Exception("Forcing rollback")
    except Exception as e:
        print("Exception:", e, flush=True)

    print("---- VIEW END ----", flush=True)
    return HttpResponse("Check console output")
