from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Project, Task, Drinks
from django.shortcuts import get_object_or_404
from .forms import CreateNewTask, CreateProjectForm


# Create your views here.
def hello(request):
    title = "MENU"
    return render(request, "hello.html", {"title": title})


def about(request):
    return HttpResponse("<h1> About page </h1>")


def projects(request):
    projects = Project.objects.values()
    return render(request, "projects.html", {"projects": projects})


def tasks(request):
    tasks = Task.objects.values()
    return render(request, "tasks.html", {"tasks": tasks})


def drinks(request):
    drinks = Drinks.objects.values()
    return render(request, "drinks.html", {"drinks": drinks})


def create_task(request):
    if request.method == "GET":
        return render(request, "create_task.html", {"form": CreateNewTask()})
    else:
        Task.objects.create(
            title=request.POST["title"],
            description=request.POST["description"],
            project_id=1,
        )
    return redirect("/tasks/")

def create_project(request):
    if request.method == 'GET':
        return render(request, "create_project.html", {"form": CreateProjectForm()})
    else:
        Project.objects.create(
            name=request.POST["title"],
        )
    return redirect("/projects/")

