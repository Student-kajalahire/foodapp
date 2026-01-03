from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required 

def register(request):
    if request.method=="POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data.get('username')
            messages.success(request,f"welcome {username} your account successfully created")
            return redirect('food:index')
    else:
        form=RegisterForm()
        return render(request, 'users/register.html', {'form':form})
    return redirect('login')

@login_required
def profilepage (request):
    return render(request,'users/profile.html')
