from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ContactForm

FEATURED_PROGRAMS = [
    {
        'title': 'Strength Foundations',
        'description': 'Build balanced full-body strength with progressive resistance blocks led by certified coaches.',
        'level': 'Beginner–Intermediate',
        'duration': '8 Weeks',
    },
    {
        'title': 'Endurance & Conditioning',
        'description': 'Elevate stamina, pacing, and aerobic capacity through structured interval and tempo work.',
        'level': 'All Levels',
        'duration': '6 Weeks',
    },
    {
        'title': 'Mobility & Recovery',
        'description': 'Restore joint range of motion, posture, and recovery so you stay consistent year-round.',
        'level': 'All Levels',
        'duration': '4 Weeks',
    },
]


def home(request):
    return render(
        request,
        'core/home.html',
        {'featured_programs': FEATURED_PROGRAMS},
    )


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(
                request,
                f"Thanks, {form.cleaned_data['name']}! Our team has received your message and will reply shortly.",
            )
            return redirect('core:contact')
        messages.error(request, 'Please correct the errors below before submitting.')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')
