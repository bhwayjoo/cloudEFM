from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task


def task_list(request):
    """
    View to display all tasks and handle adding new tasks.
    """
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Task.objects.create(title=title)
            messages.success(request, f'Task "{title}" added successfully!')
        else:
            messages.error(request, 'Task title cannot be empty!')
        return redirect('task_list')
    
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def task_delete(request, pk):
    """
    View to delete a specific task.
    """
    task = get_object_or_404(Task, pk=pk)
    task_title = task.title
    task.delete()
    messages.success(request, f'Task "{task_title}" deleted successfully!')
    return redirect('task_list')
