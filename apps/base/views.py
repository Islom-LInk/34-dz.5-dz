from django.shortcuts import render
from apps.base.models import MyBaseInfo
# Create your views here.

def dark_view(request):
    info = MyBaseInfo.objects.first() 
    return render(request, 'dark.html', {'info': info})
