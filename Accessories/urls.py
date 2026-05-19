from django.urls import path
from Accessories.views import *
app_name="any"

urlpatterns=[
    path('earrings/',earrings,name='earrings'),
]

