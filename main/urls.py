from django.urls import path
from . import views

# URL patterns for the main app
# Each path maps a URL to a view function
urlpatterns = [
    path('', views.home, name='home'),  # Homepage - maps to home view
]
