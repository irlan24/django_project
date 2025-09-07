from django.urls import path
from .views import user_modal_view

urlpatterns = [
    
    path("modal/", user_modal_view, name="user_modal"),
    
]






