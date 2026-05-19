from django.shortcuts import render

# Create your views here.
def refrigerator(request):
    return render(request,'refrigerator.html')



def iphones(request):
    return render(request,'iphones.html')