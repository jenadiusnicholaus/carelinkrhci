
from django.shortcuts import render


def home(request):
	return render(request, 'home.html')

def about(request):
	return render(request, 'about.html')

def howitworks(request):
	return render(request, 'howitworks.html')

def donate(request):
	return render(request, 'donate.html')

def login_view(request):
	return render(request, 'login.html')
