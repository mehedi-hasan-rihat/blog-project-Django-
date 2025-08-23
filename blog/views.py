from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Post
from .forms import PostForm

def home(request):
    """
    Shows the homepage of the blog, which lists all posts.

    :param request: the HTTP request object
    :return: a rendered HTML page
    """
    posts = Post.objects.all().order_by('-created_at')  # newest first
    return render(request, 'blog/home.html', {'posts': posts})

def post_detail(request, post_id):
    """
    Shows the detail of a single blog post.

    :param request: the HTTP request object
    :param post_id: the id of the Post object to show
    :return: a rendered HTML page
    """
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'blog/post_detail.html', {'post': post})


def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)  # don't save yet
            post.author = request.user      # set the author
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'blog/create_post.html', {'form': form})