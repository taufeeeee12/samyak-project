from django.shortcuts import render

# Create your views here.
def Home(request):
    return render(request,'home.html')
def About(request):
    return render(request,'about.html')
def Course(request):
    return render(request,'course.html')
def Trainer(request):
    return render(request,'trainer.html')
def Intership(request):
    return render(request,'intership.html')