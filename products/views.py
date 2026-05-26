from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView

from blog.models import BannerModel
from products.models import ProductModel, CategoryModel, BrandModel, SizeModel, ColorModel


class ProductListView(ListView):
    template_name = 'shop.html'
    context_object_name = 'products'
    paginate_by = 9

    def get_queryset(self):
        qs = ProductModel.objects.order_by('-pk')
        q = self.request.GET.get('q')
        category = self.request.GET.get('category')
        brand = self.request.GET.get('brand')
        size = self.request.GET.get('size')
        color = self.request.GET.get('color')

        if q:
            qs = qs.filter(name__icontains=q)

        if category:
            qs = qs.filter(category__id__icontains=category)

        if brand:
            qs = qs.filter(brand__id__icontains=brand)

        if size:
            qs = qs.filter(sizes__id__in=size)

        if color:
            qs = qs.filter(colors__id__in=color)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CategoryModel.objects.all()
        context['brands'] = BrandModel.objects.all()
        context['sizes'] = SizeModel.objects.all()
        context['colors'] = ColorModel.objects.all()

        return context


class HomeListView(ListView):
    template_name = 'index.html'
    queryset = ProductModel.objects.order_by('-pk')[:3]
    context_object_name = 'products'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CategoryModel.objects.order_by('-pk')[:3]
        context['banner'] = BannerModel.objects.order_by('-pk').first()
        return context


class ProductDetailView(DetailView):
    template_name = 'shop-single.html'
    model = ProductModel
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_products'] = self.get_object().category.products.order_by('-pk').exclude(
            pk=self.get_object().pk)[:10]
        return context


@login_required
def create_wishlist(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)

    if request.user in product.wishlist.all():
        product.wishlist.remove(request.user)
    else:
        product.wishlist.add(request.user)

    product.save()

    return redirect(request.GET.get('next', '/'))


@login_required
def wishlist_list(request):
    products = request.user.wishlist.all()

    context = {
        'products': products,
    }

    return render(request, 'wishlist.html', context)


@login_required
def delete_wishlist(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)

    if request.user in product.wishlist.all():
        product.wishlist.remove(request.user)

    product.save()

    return redirect(request.GET.get('next', '/'))


@login_required
def create_cart(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)

    if request.user in product.cart.all():
        product.cart.remove(request.user)
    else:
        product.cart.add(request.user)

    product.save()

    return redirect(request.GET.get('next', '/'))


@login_required
def cart_list(request):
    products = request.user.cart.all()
    related = ProductModel.objects.order_by('-pk')[:20]

    context = {
        'products': products,
        'related': related,
    }

    return render(request, 'cart.html', context)


@login_required
def delete_cart(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)

    if request.user in product.cart.all():
        product.cart.remove(request.user)

    product.save()

    return redirect(request.GET.get('next', '/'))
