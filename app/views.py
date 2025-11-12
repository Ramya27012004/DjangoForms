from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
# Create your views here.
from app.forms import *
def stdjform(request):
    ESDJFO=studentdjforms()
    d={'ESDJFO':ESDJFO}
    if request.method=='POST':
        SFDO=studentdjforms(request.POST)
        if SFDO.is_valid():
            stname=SFDO.cleaned_data['stname']
            stage=SFDO.cleaned_data['stage']
            gender=SFDO.cleaned_data['gender']
            cource=SFDO.cleaned_data['cource']
            password=SFDO.cleaned_data['password']
            address=SFDO.cleaned_data['address']
            TSO=Student.objects.get_or_create(stname=stname,stage=stage,gender=gender,cource=cource,password=password,address=address)
            if TSO[1]:
                return HttpResponse('created')
            else:
                return HttpResponse('alredy created')
        else:
            return HttpResponse('invaild data')

    return render(request,'stdjform.html',d)