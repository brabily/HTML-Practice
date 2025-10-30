from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")  # comes from name="username"
        password = request.POST.get("password")  # comes from name="password"
        return HttpResponse(f"Hello {username}, your password is {password}")
    return HttpResponse("Please submit the form.")