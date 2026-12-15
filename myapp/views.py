from django.shortcuts import redirect, render , get_object_or_404
from django.contrib.auth import login , logout
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import RegisterForm


# Create your views here.


def Login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request , data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request , user)

            return redirect('drashboard')
    else:
        form = AuthenticationForm(request)

    return render(request , 'login.html' , {'form' : form})


def Register(request):
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request , user)

            return redirect('drashboard')
    else:
        form = RegisterForm()

    return render(request , 'register.html' , {'form' : form})


@login_required
def Drashboard(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        
        Task.objects.create(
            user = request.user,
            title = title
        )
        return redirect('drashboard')
    
    tasks = Task.objects.filter(user=request.user).order_by('completed')

    return render(request , 'drashboard.html' , {'tasks' : tasks})


def delete_task(request , id):

    task = Task.objects.filter(id=id)

    task.delete()

    return redirect('drashboard')


def edit_task(request , id):
    task = get_object_or_404(Task , id=id , user=request.user)
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()
   
    
    return redirect('drashboard')

def toggle_task(request , id):
    if request.method == 'POST':
        task = get_object_or_404(
            Task, 
            id=id, 
            user=request.user
        )
        task.completed = not task.completed

        task.save()
        return redirect('drashboard')

@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')
