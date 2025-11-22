from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'website.html')
def supportpage(request):
    return render(request,'support.html')
def gamespage(request):
    return render(request,'games.html')
