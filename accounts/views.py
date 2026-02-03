from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.models import User
from .models import *
from .form import *


class RegisterView(View):
    def get(self, request):
        form = UserRegisterForm()
        return render(request, 'accounts/register.html', {'form':form})

    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            mn = User.objects.create_user(cd['username'], cd['email'], cd['password'])
            return redirect('accounts:register')
        return render(request, 'accounts/register.html', {'form':form})