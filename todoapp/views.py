from django.shortcuts import render,redirect
from .models import task

def index(request):
    tasks=task.objects.all()
    if request.method =='POST':
        a=request.POST.get('item')
        b=request.POST.get('description')
        c=request.POST.get('priority')
        task.objects.create(name=a,description=b,priority=c)
        return redirect('index')
    return render(request,'index.html',{'tasks':tasks})
def delete(request,id):
    task.objects.filter(id=id).delete()
    return redirect('index')
def edit(request,id):
    a=task.objects.get(id=id)
    a.completed=not a.completed
    a.save()
    return redirect('index')