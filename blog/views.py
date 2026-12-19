from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Post, Category, Comment
from .forms import CommentForm

# def home_view(request):
#     all_posts = Post.objects.filter(
#         status='published'
#     ).select_related('author', 'category')

#     search_query = request.GET.get('q', '').strip()

#     if search_query:
#         all_posts = all_posts.filter(
#             Q(title__icontains=search_query) |
#             Q(content__icontains=search_query) |
#             Q(category__name__icontains=search_query) |
#             Q(author__username__icontains=search_query)
#         )

#     featured_post = all_posts.filter(featured=True).first()

#     latest_posts = all_posts

#     if featured_post:
#         latest_posts = latest_posts.exclude(pk=featured_post.pk)

#     paginator = Paginator(latest_posts, 6)
#     page_obj = paginator.get_page(request.GET.get('page'))

#     categories = Category.objects.all()

#     context = {
#         'featured_post': featured_post,
#         'posts': page_obj,
#         'page_obj': page_obj,
#         'categories': categories,
#         'search_query': search_query,
#     }


def home_view(request):
    posts = Post.objects.filter(
        status='published'
    ).select_related('author', 'category')

    search_query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()

    # Search articles
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query) |
            Q(author__username__icontains=search_query)
        )

    # Filter by category
    if category_slug:
        posts = posts.filter(category__slug=category_slug)

    # Featured article
    featured_post = posts.filter(featured=True).first()

    # Remove featured article from latest articles
    latest_posts = posts.exclude(
        pk=featured_post.pk
    ) if featured_post else posts

    # Pagination
    paginator = Paginator(latest_posts, 6)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'featured_post': featured_post,
        'posts': page_obj,
        'page_obj': page_obj,
        'categories': Category.objects.all(),
        'search_query': search_query,
        'selected_category': category_slug,
    }

    return render(request, 'home.html', context)


def post_detail_view(request, slug):
    post = get_object_or_404(
        Post.objects.select_related('author', 'category'),
        slug=slug
    )

    # Draft posts are visible only to their authors.
    if post.status != 'published' and post.author != request.user:
        raise Http404("This article is not available.")
    comments = post.comments.filter(
        active=True
    ).select_related('author')

    comment_form = CommentForm()

    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'total_likes': post.likes.count(),
        'is_liked': (
            request.user.is_authenticated and
            post.likes.filter(pk=request.user.pk).exists()
        ),
    }

    return render(
        request,
        'blog/post_detail.html',
        context
    )
    # return render(request, 'blog/post_detail.html', {'post': post})



@login_required
@require_POST
def add_comment(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()

        messages.success(request, 'Comment added successfully!')

    return redirect('post_detail', slug=slug)


@login_required
@require_POST
def toggle_like(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    if post.likes.filter(pk=request.user.pk).exists():
        post.likes.remove(request.user)
        messages.info(request, 'You removed your like.')
    else:
        post.likes.add(request.user)
        messages.success(request, 'You liked this article!')

    return redirect('post_detail', slug=slug)
