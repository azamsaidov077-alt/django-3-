from django.urls import path
from . import views
urlpatterns = [
    path('salom1',views.salom1),
    path('yigindi',views.yigindi),
    path('matn_uzunligi',views.matn_uzunligi),
]