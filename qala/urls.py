from django.urls import path
from .views import aa, ss, dd

urlpatterns = [
    path('uzb/',aa),
    path('qrr/', ss),
    path('eng/', dd)
]