from django.shortcuts import render


def index(request):
    context = {
        'eyebrow': 'Athletes',
        'title': 'Your training life in one place.',
        'description': 'Designed so athletes spend less time searching for schedules and more time focused on training.',
        'items': [
            {
                'tag': 'Programs',
                'title': 'Clear Roadmaps',
                'description': 'See exactly which training block you are in, upcoming focus weeks, and assigned workouts.',
                'meta': 'Updated weekly',
            },
            {
                'tag': 'Classes',
                'title': 'Effortless Booking',
                'description': 'Browse daily coached sessions, check spots, and keep your training week balanced.',
                'meta': 'Morning & evening slots',
            },
            {
                'tag': 'Records',
                'title': 'Personal History',
                'description': 'Keep your best lifts, conditioning times, and coach notes organized from day one.',
                'meta': 'Always accessible',
            },
        ],
        'cta_url_name': 'accounts:register',
        'cta_label': 'Create athlete profile',
        'cta_button': 'Join as an Athlete',
    }
    return render(request, 'app_pages/module_overview.html', context)
