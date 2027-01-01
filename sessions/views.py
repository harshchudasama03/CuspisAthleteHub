from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Fitness Classes',
        'title': 'Coached sessions, every day.',
        'description': 'Explore our weekly lineup of small-group classes designed for focused coaching and reliable scheduling.',
        'schedule_rows': [
            {'class_name': 'Morning Strength', 'time': 'Mon / Wed / Fri · 7:00 AM', 'coach': 'Maya Patel', 'focus': 'Strength'},
            {'class_name': 'Tempo Conditioning', 'time': 'Tue / Thu · 6:30 AM', 'coach': 'Daniel Brooks', 'focus': 'Endurance'},
            {'class_name': 'Core & Mobility Flow', 'time': 'Mon / Wed · 6:00 PM', 'coach': 'Elena Novak', 'focus': 'Mobility'},
            {'class_name': 'Athletic Power Lab', 'time': 'Thu · 6:00 PM', 'coach': 'Maya Patel', 'focus': 'Strength'},
            {'class_name': 'Weekend Endurance Run', 'time': 'Sat · 7:30 AM', 'coach': 'Daniel Brooks', 'focus': 'Endurance'},
        ],
        'cta_url_name': 'accounts:register',
        'cta_button': 'Reserve Your Spot',
    }
    return render(request, 'app_pages/module_overview.html', context)
