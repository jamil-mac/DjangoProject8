from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from users.forms import RegistrationForm, LoginForm, UserUpdateForm


def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)
            return redirect('products:home')
    else:
        form = RegistrationForm()

    context = {
        'form': form,
    }

    return render(request, 'register.html', context)


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(username=username, password=password)

            if user:
                login(request, user)
                return redirect('products:home')
    else:
        form = LoginForm()

    context = {
        'form': form,
    }

    return render(request, 'login.html', context)


def logout_view(request):
    logout(request)
    return redirect('products:home')


@login_required
def profile_view(request):
    user = request.user
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES or None, instance=user)

        if form.is_valid():
            form.save()
            return redirect('users:profile')

    else:
        form = UserUpdateForm(instance=user)

    wishlist_products = request.user.wishlist.all()
    cart_products = request.user.cart.all()

    context = {
        'user': user,
        'form': form,
        'wishlist_products': wishlist_products,
        'cart_products': cart_products,
    }

    return render(request, 'profile.html', context)
