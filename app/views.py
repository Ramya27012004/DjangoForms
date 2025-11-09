from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
from app.forms import *
def stdjform(request):
    ESDJFO=studentdjforms()
    d={'ESDJFO':ESDJFO}
    if request.method=='POST':
        SFDO=studentdjforms(request.POST)
        if SFDO.is_valid():
            return HttpResponse(str(SFDO.cleaned_data))
        else:
            return HttpResponse('invaild data')
    return render(request,'stdjform.html',d)