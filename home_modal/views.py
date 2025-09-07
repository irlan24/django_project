from django.shortcuts import render, redirect
from careers.models import Post

# Create your views here.
def user_modal_view(request):
    return render(request, "home_modal/user_modal.html")


