import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

@csrf_exempt
def telemetry(request):
    if request.method != "POST":
        return JsonResponse({"ok": False, "error": "POST only"}, status=405)

    data = json.loads(request.body.decode("utf-8"))

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "live_trolleys",
        {"type": "trolley_update", "data": data}
    )

    return JsonResponse({"ok": True})