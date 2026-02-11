from django.shortcuts import render

from .utils import check_password_strength
from .utils import generate_strong_password

def index(request):
    return render(request, "PasswordApp/index.html")

def suggest_password(request):
    password = generate_strong_password()
    
    return render(
        request,
        "PasswordApp/suggest_pass.html",
        {"password": password}
    )

def check_password(request):

    if request.method == "POST":
        password = request.POST.get("password")
        result = check_password_strength(password)

        return render(
            request,
            "PasswordApp/check_pass.html",
            {"result": result}
        )

    return render(request, "PasswordApp/check_pass.html")


