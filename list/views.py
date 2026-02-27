from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Task, TaskList

def home(request):
    today = timezone.now().date()
    tasks = Task.objects.filter(due_date=today, completed=False)
    lists = TaskList.objects.all()
    return render(request, "list/tasks.html", {"tasks": tasks, "title": "Today"})

def upcoming_tasks(request):
    today = timezone.now().date()
    tasks = Task.objects.filter(due_date__gt=today, completed=False)
    return render(request, "list/tasks.html", {"tasks": tasks, "title": "Upcoming"})


def scheduled_tasks(request):
    tasks = Task.objects.filter(due_date__isnull=False, completed=False)
    return render(request, "list/tasks.html", {"tasks": tasks, "title": "Scheduled"})


def completed_tasks(request):
    tasks = Task.objects.filter(completed=True)
    return render(request, "list/tasks.html", {"tasks": tasks, "title": "Completed"})


def tasks_by_list(request, list_id):
    task_list = TaskList.objects.get(id=list_id)
    tasks = task_list.tasks.filter(completed=False)
    return render(request, "list/tasks.html", {"tasks": tasks, "title": task_list.name})
# Create your views here.

def today_tasks(request):
    today = timezone.now().date()

    show_form = request.GET.get("add") == "true"

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        due_date = request.POST.get("due_date")
        list_id = request.POST.get("task_list")

        task_list = None
        if list_id:
            task_list = TaskList.objects.get(id=list_id)

        if title:
            Task.objects.create(
                title=title,
                description=description,
                due_date=due_date if due_date else today,
                task_list=task_list
            )

        show_form = True  # keep form open after submit

    tasks = Task.objects.filter(due_date=today, completed=False)
    lists = TaskList.objects.all()

    return render(request, "list/tasks.html", {
        "tasks": tasks,
        "lists": lists,
        "title": "Add Task",
        "show_form": show_form
    })

def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":
        task.completed = True
        task.save()

    return redirect(request.META.get("HTTP_REFERER", "today"))