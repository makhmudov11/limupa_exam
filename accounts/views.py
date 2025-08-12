from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView, FormView

from accounts.forms import RegisterForm, LoginForm, User
from accounts.models import CustomUser


# Create your views here.

class LoginView(FormView):
    template_name = 'accounts/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('pages:home')

    def form_valid(self, form):
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password')
        user = authenticate(self.request, email, password)
        if user:
            login(request=self.request, user=user)
            return super().form_valid(form)
        else:
            messages.error(self.request, "Siz oldin royhatdan otishingiz kerak")
            return redirect('accounts:register')

    def form_invalid(self, form):
        return super().form_invalid(form)


class RegisterView(FormView):
    template_name = 'accounts/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('pages:home')

    def form_valid(self, form):
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password')
        if User.objects.filter(email=email).exists():
            messages.error(self.request, "Siz allaqachon royhatdan o'tkansiz")
            return redirect('accounts:login')

        user = form.save(commit=False)
        user.set_password(password)
        user.save()

        user = authenticate(self.request, email=email, password=password)
        if user:
            login(self.request, user=user)
            messages.success(self.request, "Muvaffaqiyatli tizimga kirdingiz, Xush kelibsiz! ")
            return super().form_valid(form)
        else:
            messages.error(self.request, 'Tizimga kirishda xatolik yuz berdi')
            return self.form_invalid(form)

    def form_invalid(self, form):
        print(form.errors)
        return super().form_invalid(form)

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "Siz tizimdan chiqdingiz.")
        return redirect('pages:home')


class MyProfileView(TemplateView):
    template_name = 'accounts/accounts.html'