from django import template

from blog.models import CommentLikeModel

register = template.Library()


@register.simple_tag()
def heart_icon(request, product):
    return "fa-solid fa-heart" if request.user in product.wishlist.all() else "far fa-heart"

@register.simple_tag()
def comment_heart_icon(user, comment):
    like = CommentLikeModel.objects.filter(user=user, comment=comment).exists()

    return "fa-solid fa-heart" if like else "far fa-heart"
