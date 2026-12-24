from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, TemplateView


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "users/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        social = self.request.user.social_auth.all().first()
        context['social_account'] = social
        return context


class LoginUser(LoginView):
    template_name = 'users/login.html'


class LogoutUser(LogoutView):
    next_page = reverse_lazy('blog:index')


class RegisterView(CreateView):
    template_name = "users/registration.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("users:profile")

    def form_valid(self, form):
        user = form.save(commit=False)
        user.save()
        login(self.request, user)
        return redirect(self.success_url)


class SocialAuthView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "users/profile.html"
    context_object_name = "user"
