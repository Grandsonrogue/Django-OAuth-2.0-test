from django.views.generic import DetailView, ListView, TemplateView

from .models import Post


class PostList(ListView):
    model = Post
    template_name = 'blog/index.html'
    context_object_name = 'posts'


class PostDetail(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'


class About(TemplateView):
    template_name = 'blog/about.html'
