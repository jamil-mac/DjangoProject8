from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView

from blog.models import PostModel, CommentModel, CommentLikeModel


class PostListView(ListView):
    template_name = 'about.html'
    queryset = PostModel.objects.order_by('-created_at')
    context_object_name = 'posts'


def blog_detail(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    comments = post.comments.order_by('-created_at')

    if request.method == 'POST':
        text = request.POST.get("text")

        if len(text) != 0:
            CommentModel.objects.create(
                user=request.user,
                post=post,
                text=text
            )

            return redirect("blog:blog-detail", pk=pk)


    context = {
        'post': post,
        'comments': comments,
    }

    return render(request, 'blog-detail.html', context)


@login_required
def comment_like(request, pk):
    comment = get_object_or_404(CommentModel, pk=pk)

    like = CommentLikeModel.objects.filter(user=request.user, comment=comment).exists()

    if like:
        CommentLikeModel.objects.filter(user=request.user, comment=comment).delete()

    else:
        CommentLikeModel.objects.create(user=request.user, comment=comment)

    return redirect(request.GET.get('next', '/'))
