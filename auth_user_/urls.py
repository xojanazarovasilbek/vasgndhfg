from django.urls import path 
from .views import *

urlpatterns = [
    path('regis/', RegisterApi.as_view()),
    path('login/',LoginApiView.as_view()),
    path('lagout/',LogautApi.as_view())

]
