from blog.models import Category, Post
from django.shortcuts import get_object_or_404, render

from blogicum.constants import POSTS_ON_MAIN_PAGE


def index(request):
    posts = Post.objects.published()[:POSTS_ON_MAIN_PAGE]
    return render(request, 'blog/index.html', {'post_list': posts})


def post_detail(request, post_id):
    post = get_object_or_404(Post.objects.published(), id=post_id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        is_published=True,
        slug=category_slug,
    )
    posts = category.posts.published()
    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': posts},
    )
