from django.shortcuts import render, redirect
from .models import Task
from django.shortcuts import get_object_or_404
# Create your views here.


def home(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        task_title = request.POST.get('task')
        description = request.POST.get('description')
        photo = request.FILES.get('photo')
        if task_title:
            Task.objects.create(
                title=task_title,
                description=description,
                photo=photo
            ) # Save to DB
    return redirect('home')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('home')

from django.conf import settings

def add_task_page(request):
    print("DIRS:", settings.TEMPLATES[0]['DIRS'])
    print("APP_DIRS:", settings.TEMPLATES[0]['APP_DIRS'])
    return render(request, 'add_task.html')

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.title = request.POST.get('task')
        task.description = request.POST.get('description')
        if 'photo' in request.FILES:
            task.photo = request.FILES['photo']
        task.save()
        return redirect('home')
    return render(request, 'edit_task.html', {'task': task})