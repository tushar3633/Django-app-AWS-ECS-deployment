from django.http import HttpResponse, JsonResponse
import datetime

def hello_world(request):
    return HttpResponse("<html><body>Hello World</body></html>")

def health_check(request):
    return JsonResponse({
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat()
    })