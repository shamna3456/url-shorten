from django.shortcuts import render,redirect
from django.http import HttpResponseNotFound
from django.views.generic import TemplateView,FormView
from .models import urlModel
from .forms import urlForm
import random,string
from django.views import View
from django.contrib import messages
# Create your views here.
class FirstView(TemplateView):
    template_name='first.html'
class Home(View):
    def get(self,request):
        form=urlForm()
        return render(request,'index.html',{"form":form})
    def post(self,request):
        form=urlForm(request.POST)
        if form.is_valid():
            code = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
            urlModel.objects.create(**form.cleaned_data,shrt_url=code)
            short_url = request.build_absolute_uri(f'/{code}')
            return render(request, 'index.html', {'form': form, 'short_url': short_url})
        
def redirect_url(request, code):
    obj = urlModel.objects.filter(shrt_url=code).first()
    if obj:
        return redirect(obj.long_url) 
    else:
        messages.error(request,"Url Does Not Exist!!!")
        return render(request,'index.html')