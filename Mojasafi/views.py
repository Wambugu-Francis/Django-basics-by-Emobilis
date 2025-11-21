from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request, 'contact us.html')
def gallery(request):
    return render(request, 'gallery.html')
def ourservices(request):
    return render(request, 'ourservices.html')
def ourproducts(request):
    return render(request, 'ourproducts.html')
