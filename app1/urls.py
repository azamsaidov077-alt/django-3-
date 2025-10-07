from django.urls import path
from . import views
urlpatterns = [
    path('salom',views.salom),
    path('yoshi',views.yosh),
    path('kvadrat',views.kvadrat),
]