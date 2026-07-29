from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Hello, Geeks!</h1>")

def index(request):
    return HttpResponse("Hello, Geeks! Welcome to your first Django app.")