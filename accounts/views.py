from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import SignupForm, EmailLoginForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend='accounts.backends.EmailBackend')
            messages.success(
                request,
                'Your account was created successfully!'
            )
            return redirect('dashboard')

    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {
        'form': form
    })


# def login_view(request):

#     if request.user.is_authenticated:
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = AuthenticationForm(
#             request,
#             data=request.POST
#         )

#         if form.is_valid():
#             user = form.get_user()

#             login(request, user)

#             messages.success(
#                 request,
#                 f'Welcome back, {user.username}!'
#             )

#             return redirect('dashboard')

#     else:
#         form = AuthenticationForm()

#     return render(request, 'accounts/login.html', {
#         'form': form
#     })



def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = EmailLoginForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        login(request, form.user)
        return redirect('dashboard')

    return render(request, 'accounts/login.html', {
        'form': form
    })


@login_required
def logout_view(request):

    if request.method == 'POST':

        logout(request)

        messages.success(
            request,
            'You have successfully logged out.'
        )

        return redirect('home')

    return redirect('dashboard')

# Create your views here.
