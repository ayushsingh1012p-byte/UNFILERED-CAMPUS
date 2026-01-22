from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import Post, Profile
from .forms import RegisterForm, PostForm, CommentForm
import random
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, "login.html", {'error': 'Invalid credentials'})
    
    return render(request, "login.html")


def generate_anon_name():
    return "Anon" + str(random.randint(10000,99999))

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            Profile.objects.create(
                user=user,
                anonymous_name=generate_anon_name()
            )

            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, "register.html", {'form': form})


@login_required
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "home.html", {'posts': posts})


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, "create_post.html", {'form': form})


@login_required
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all()

    if request.method == "POST":
        form = CommentForm(request.POST, request.FILES)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            return redirect('post_detail', id=id)
    else:
        form = CommentForm()

    return render(request, "post_detail.html", {
        'post': post,
        'comments': comments,
        'form': form
    })

@login_required
def like_post(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('home')


def home(request):
    search = request.GET.get('search')
    category = request.GET.get('category')

    posts = Post.objects.all().order_by('-created_at')

    if search:
        posts = posts.filter(content__icontains=search)

    if category:
        posts = posts.filter(category=category)

    return render(request, "home.html", {'posts': posts})



def logout_view(request):
    logout(request)
    return redirect('register')



