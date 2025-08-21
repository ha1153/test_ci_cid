
from django.http import HttpResponse

def health(request):
    return HttpResponse("ok")

def home(request):
    return HttpResponse("<h1>EB Django Test</h1><p>It works!</p>")
