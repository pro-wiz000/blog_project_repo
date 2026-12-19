
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from blog.models import Post
from .forms import PostForm


@login_required
def dashboard_view(request):
    posts = Post.objects.filter(
        author=request.user
    ).select_related('category')

    context = {
        'posts': posts,
        'total_posts': posts.count(),
        'published_posts': posts.filter(status='published').count(),
        'draft_posts': posts.filter(status='draft').count(),
    }

    return render(request, 'dashboard/dashboard.html', context)


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.featured = False
            post.save()

            messages.success(request, 'Article created successfully!')
            return redirect('dashboard')

    else:
        form = PostForm()

    return render(request, 'dashboard/post_form.html', {
        'form': form,
        'page_title': 'Create New Article'
    })


@login_required
def edit_post(request, pk):
    post = get_object_or_404(
        Post,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():
            post = form.save(commit=False)

            # Preserve the existing featured status.
            post.featured = Post.objects.get(pk=post.pk).featured

            post.save()
            
            messages.success(request, 'Article updated successfully!')
            return redirect('dashboard')

    else:
        form = PostForm(instance=post)

    return render(request, 'dashboard/post_form.html', {
        'form': form,
        'page_title': 'Edit Article'
    })


@login_required
def delete_post(request, pk):
    post = get_object_or_404(
        Post,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Article deleted successfully!')
        return redirect('dashboard')

    return render(request, 'dashboard/delete_post.html', {
        'post': post
    })
