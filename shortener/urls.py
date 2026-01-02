from django.urls import path
from .views import *


urlpatterns = [
    path('api/v1/urls/',CreateShortURL.as_view()),
    path('<str:short_url>/',redirect_short_url),
]