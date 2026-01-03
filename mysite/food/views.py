from django.template import loader
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import item
from .forms import itemform
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
# Create your views here.
def index(request):
    item_list= item.objects.all()
    template= loader.get_template('food/index.html')
    context={
               'item_list':item_list,
    }

    #return HttpResponse(template.render (context,request))
    return render (request ,'food/index.html',context)

class IndexClassView(ListView):
    model=item
    template_name='food/index.html'
    context_object_name='item_list'

def about(request):
    return HttpResponse("this is an about view <b>")
def service(request):
    return HttpResponse("this is an service view<h1>")
def info(request):
    return HttpResponse("this is an info view<h1>")

def detail(request,item_id):
    item1 = item.objects.get(pk=item_id)
    context= {
        'item1' : item1,
    }
    return render(request,'food/detail.html',context)

class FoodDetail(DetailView):
    model=item
    template_name='food/detail.html'
    context_object_name='item1'
    


def create_item(request):
    form =itemform(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('food:index')
    
    return render(request,'food/item-form.html',{'form':form})

class CreateItem(CreateView):
    model=item
    fields=['item_name','item_desc','item_price','item_image']
    template_name='food/item-form.html'
    def form_valid(self,form):
        form.instance.user_name=self.request.user
        return super().form_valid(form)

def update_item(request,id):
    item1=item.objects.get(id=id)
    form=itemform(request.POST or None, instance=item1)
    if form.is_valid():
        form.save()
        return redirect('food:index')
    return render(request,'food/item-form.html',{'form':form,'item1':item1})

def delete_item(request,id):
    item1=item.objects.get(id=id)
    if request.method=='POST':
        item1.delete()
        return redirect('food:index')
    return render(request,'food/item-delete.html',{'item1':item1})


    
    

    

