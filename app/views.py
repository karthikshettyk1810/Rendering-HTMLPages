from django.shortcuts import render

# Create your views here.
def quotes(request):
    return render(request,'quotes.html')

def products(request):
    return render(request,'products.html')

def timer(request):
    return render(request,'timer.html')

def background(request):
    return render(request,'background.html')