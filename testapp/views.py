from django.shortcuts import render, HttpResponse

# Create your views here.
def home(request):
    a = ["a", 'b', 'c']
    return render(request, 'testapp/home.html', {'a':a})