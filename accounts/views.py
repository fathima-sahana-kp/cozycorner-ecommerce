from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from .models import CustomerProfile


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            CustomerProfile.objects.create(user=user)

            login(request, user)

            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    customer_profile, created = CustomerProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            instance=customer_profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=customer_profile)

    return render(
        request,
        'accounts/profile.html',
        {'form': form}
    )