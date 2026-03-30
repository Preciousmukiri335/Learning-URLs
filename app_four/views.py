from django.shortcuts import render

def app_fourtemplates(request):
    return render(request, 'base.html')