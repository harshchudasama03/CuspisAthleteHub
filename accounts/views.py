from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import RegisterForm


def index(request):
    context = {
        'eyebrow': 'Accounts',
        'title': 'Your training identity, simplified.',
        'description': 'One secure account connects your training programs, class bookings, workout logs, and personal records.',
        'items': [
            {
                'tag': 'Athletes',
                'title': 'Personal Hub',
                'description': 'View active programs, reserve upcoming classes, and keep every workout milestone recorded.',
                'meta': 'Included with every membership',
            },
            {
                'tag': 'Coaches',
                'title': 'Coaching Workspace',
                'description': 'Coordinate workout plans, review athlete progress, and lead organized training cohorts.',
                'meta': 'Staff access',
            },
            {
                'tag': 'Administrators',
                'title': 'Operations Control',
                'description': 'Manage athlete profiles, coach rosters, memberships, and program availability effortlessly.',
                'meta': 'Admin access',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'Create account',
        'cta_button': 'Create Account',
    }
    return render(request, 'app_pages/module_overview.html', context)


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            messages.success(
                request,
                'Your account request has been received. Welcome to Cuspis Athlete Hub.',
            )
            return redirect('accounts:register')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
