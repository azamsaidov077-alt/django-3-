from django.urls import path
from . import views
urlpatterns = [
    path('juft',views.juft),
    path('toq',views.toq),
    path('max_son',views.max_son),
]