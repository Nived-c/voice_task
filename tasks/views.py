from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Task
from django.utils import timezone

def home(request):
    tasks = Task.objects.all()

    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(
                title=title,
                date=timezone.now().date(),
                time=timezone.now().time()
            )
        return redirect('home')

    return render(request, 'home.html', {'tasks': tasks})


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('home')