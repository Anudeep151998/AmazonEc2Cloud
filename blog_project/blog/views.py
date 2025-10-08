from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Post, Comment, Like
from .forms import PostForm, SignUpForm, CommentForm
from .models import Profile


# Homepage (list of posts)
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/post_list.html', {'posts': posts})


# Post detail (with comments + like/dislike)
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all().order_by('-created_at')

    # Handle comment form
    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.error(request, "You must be logged in to comment.")
            return redirect("login")
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = CommentForm()

    return render(request, "blog/post_detail.html", {
        "post": post,
        "comments": comments,
        "form": form,
        "likes": post.total_likes,       # Access as property
        "dislikes": post.total_dislikes, # Access as property
    })


# Like/Dislike functionality (AJAX supported)
@login_required
def like_dislike_post(request, pk, action):
    post = get_object_or_404(Post, pk=pk)
    value = 'like' if action == 'like' else 'dislike'

    like_obj, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created and like_obj.value == value:
        like_obj.delete()  # toggle off
    else:
        like_obj.value = value
        like_obj.save()

    # AJAX response
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'likes': post.total_likes,
            'dislikes': post.total_dislikes
        })

    return redirect('post_detail', pk=pk)


# Login view
def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("post_list")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "blog/login.html")


# Logout view
def logout_view(request):
    logout(request)
    return redirect("post_list")


# Create Post (only for logged-in users)
@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()
    return render(request, "blog/post_form.html", {"form": form})


# Signup view
def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("post_list")
    else:
        form = SignUpForm()
    return render(request, "blog/signup.html", {"form": form})

@login_required
def profile_view(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'blog/profile.html', {'profile': profile})