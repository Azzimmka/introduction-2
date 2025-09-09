from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    """
    Homepage view that displays a welcome message.
    This is a simple function-based view that demonstrates Django basics.
    """
    return render(request, 'main/home.html', {
        'title': 'Welcome to Django!',
        'message': 'This is your first Django project. Congratulations!'
    })
